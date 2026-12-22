import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import type { ExamTask, SavedConversation, Topic } from '../types'
import { usePracticeStore } from './practice'

const TOPIC: Topic = { id: 1, title: 'Small talk', situation: 'A relaxed chat.', opener: 'How has your week been?', custom: false, category: 'Everyday', background: null, levels: [], tasks: {} }
const CORRECTION = { original: 'I go', improved: 'I went', explanation: 'Past tense.' }
const AUDIO = new Blob(['audio'])

// A tiny backend: answers each path with the prepared [status, body], and records the requests
// it got, with the JSON they carried. Starting and saving a conversation work unless overridden.
function fakeBackend(overrides: Record<string, [number, unknown]>) {
  const replies: Record<string, [number, unknown]> = {
    '/conversations': [201, { id: 7 }],
    '/conversations/7/messages': [201, {}],
    ...overrides,
  }
  const sent: Record<string, unknown> = {}
  const calls: string[] = []
  vi.stubGlobal('fetch', async (url: string, init?: RequestInit) => {
    const path = url.replace('/api', '')
    calls.push(path)
    if (typeof init?.body === 'string') sent[path] = JSON.parse(init.body)
    const [status, body] = replies[path]
    return new Response(JSON.stringify(body), { status })
  })
  return { replies, sent, calls }
}

const heard = (text: string) => ({ text, clarity: 80, unclear_words: ['beach'], words_per_minute: null })

beforeEach(() => setActivePinia(createPinia()))
afterEach(() => vi.unstubAllGlobals())

describe('practice', () => {
  it('opens a conversation with the tutor’s first line', () => {
    const store = usePracticeStore()
    store.begin(TOPIC)
    expect(store.messages).toEqual([{ role: 'tutor', text: 'How has your week been?' }])
  })

  it('adds what the learner said, its correction, and the tutor’s reply', async () => {
    const backend = fakeBackend({
      '/transcribe': [200, heard('I go to the beach.')],
      '/conversations/7/reply': [200, { reply: 'Nice! Who with?', correction: CORRECTION }],
    })
    const store = usePracticeStore()
    store.begin(TOPIC)
    expect(await store.say(AUDIO)).toBe('Nice! Who with?')
    expect(store.messages.slice(1)).toEqual([
      {
        role: 'learner',
        text: 'I go to the beach.',
        correction: CORRECTION,
        delivery: { clarity: 80, unclearWords: ['beach'], wordsPerMinute: null },
      },
      { role: 'tutor', text: 'Nice! Who with?' },
    ])
    // The conversation is saved as it happens: started on the first thing said, then each line.
    expect(backend.calls).toEqual(['/transcribe', '/conversations', '/conversations/7/messages', '/conversations/7/reply'])
    expect(backend.sent['/conversations']).toEqual({ topic_id: 1, mode: 'speaking' })
    expect(backend.sent['/conversations/7/messages']).toEqual({
      text: 'I go to the beach.',
      delivery: { clarity: 80, unclear_words: ['beach'], words_per_minute: null },
    })
    expect(store.phase).toBe('idle')
  })

  it('starts a conversation at the level a task of the exam was chosen at', async () => {
    const backend = fakeBackend({
      '/transcribe': [200, heard('Hello.')],
      '/conversations/7/reply': [200, { reply: 'Fine.', correction: null }],
    })
    const store = usePracticeStore()
    store.begin({ ...TOPIC, category: 'Exam', levels: ['A2', 'B1'] }, 'B1')
    expect(store.level).toBe('B1')
    await store.say(AUDIO)
    expect(backend.sent['/conversations']).toEqual({ topic_id: 1, mode: 'speaking', level: 'B1' })
  })

  const task = (opener: string, card: ExamTask['card'] = null): ExamTask => ({ exam: 'B1 Preliminary', part: 'Part 2', seconds: 60, opener, card })
  const EXAM_TOPIC: Topic = {
    ...TOPIC,
    category: 'Exam',
    levels: ['A2', 'B1'],
    tasks: { A2: task('Easy?'), B1: task('Harder?', { kind: 'points', lines: ['Ideas', 'a gym'] }) },
  }

  it('opens a task of the exam with its line at the level chosen, and shows its card', () => {
    const store = usePracticeStore()
    store.begin(EXAM_TOPIC, 'B1')
    expect(store.messages).toEqual([{ role: 'tutor', text: 'Harder?' }])
    expect(store.card).toEqual({ kind: 'points', lines: ['Ideas', 'a gym'] })
    store.begin(TOPIC)
    expect(store.card).toBeNull()
  })

  it('shows the scene of a card in the learner’s own language once it is written', async () => {
    const { sent } = fakeBackend({ '/topics/scene': [200, { lines: ['공원'] }] })
    const store = usePracticeStore()
    store.begin({ ...EXAM_TOPIC, tasks: { B1: task('Look.', { kind: 'scene', lines: ['A park'] }) } }, 'B1')
    expect(store.card?.lines).toEqual(['A park'])
    await vi.waitFor(() => expect(store.card?.lines).toEqual(['공원']))
    expect(sent['/topics/scene']).toEqual({ lines: ['A park'] })
  })

  it('asks to try again when no speech was recognized', async () => {
    fakeBackend({ '/transcribe': [200, { text: '', clarity: null, unclear_words: [], words_per_minute: null }] })
    const store = usePracticeStore()
    store.begin(TOPIC)
    expect(await store.say(AUDIO)).toBeNull()
    expect(store.messages).toHaveLength(1)
    expect(store.error).toContain('No speech was recognized')
  })

  it('keeps the learner’s line when the tutor cannot reply, so the reply can be asked for again', async () => {
    const backend = fakeBackend({
      '/transcribe': [200, heard('I go to the beach.')],
      '/conversations/7/reply': [502, { detail: 'No model is configured.' }],
    })
    const store = usePracticeStore()
    store.begin(TOPIC)
    expect(await store.say(AUDIO)).toBeNull()
    expect(store.error).toContain('No model is configured.')
    expect(store.awaitingReply).toBe(true)

    backend.replies['/conversations/7/reply'] = [200, { reply: 'Nice!', correction: null }]
    backend.calls.length = 0
    expect(await store.requestReply()).toBe('Nice!')
    // What was said is already saved; only the reply is asked for again.
    expect(backend.calls).toEqual(['/conversations/7/reply'])
    expect(store.messages.map((m) => m.role)).toEqual(['tutor', 'learner', 'tutor'])
    expect(store.error).toBe('')
    expect(store.awaitingReply).toBe(false)
  })

  it('saves a line again when saving it failed, before asking for the reply', async () => {
    const backend = fakeBackend({
      '/transcribe': [200, heard('I go to the beach.')],
      '/conversations/7/messages': [500, { detail: 'The disk is full.' }],
      '/conversations/7/reply': [200, { reply: 'Nice!', correction: null }],
    })
    const store = usePracticeStore()
    store.begin(TOPIC)
    expect(await store.say(AUDIO)).toBeNull()
    expect(store.error).toContain('The disk is full.')
    expect(store.messages.map((m) => m.role)).toEqual(['tutor', 'learner'])

    backend.replies['/conversations/7/messages'] = [201, {}]
    backend.calls.length = 0
    expect(await store.requestReply()).toBe('Nice!')
    expect(backend.calls).toEqual(['/conversations/7/messages', '/conversations/7/reply'])
  })

  it('keeps one saved conversation for the turns of a session, and starts another after a restart', async () => {
    const backend = fakeBackend({
      '/transcribe': [200, heard('I go to the beach.')],
      '/conversations/7/reply': [200, { reply: 'Nice!', correction: null }],
    })
    const store = usePracticeStore()
    store.begin(TOPIC)
    await store.say(AUDIO)
    await store.say(AUDIO)
    expect(backend.calls.filter((path) => path === '/conversations')).toHaveLength(1)
    store.begin(TOPIC)
    await store.say(AUDIO)
    expect(backend.calls.filter((path) => path === '/conversations')).toHaveLength(2)
  })

  it('ignores a reply that arrives after the conversation was restarted', async () => {
    fakeBackend({
      '/transcribe': [200, heard('I go to the beach.')],
      '/conversations/7/reply': [200, { reply: 'Nice!', correction: null }],
    })
    const store = usePracticeStore()
    store.begin(TOPIC)
    const pending = store.say(AUDIO)
    store.begin(TOPIC)
    expect(await pending).toBeNull()
    expect(store.messages).toHaveLength(1)
    expect(store.phase).toBe('idle')
  })

  const REVIEW = { summary: 'You kept it going.', strengths: ['Full sentences.'], focus: [], phrases: [] }
  const TURN = {
    '/transcribe': [200, heard('I go to the beach.')],
    '/conversations/7/reply': [200, { reply: 'Nice!', correction: null }],
  } satisfies Record<string, [number, unknown]>

  it('cannot wrap up a conversation in which nothing was said', async () => {
    const backend = fakeBackend({})
    const store = usePracticeStore()
    store.begin(TOPIC)
    expect(store.canWrapUp).toBe(false)
    await store.wrapUp()
    expect(backend.calls).toEqual([])
  })

  it('wraps a conversation up with a review of it', async () => {
    const backend = fakeBackend({ ...TURN, '/conversations/7/review': [200, REVIEW] })
    const store = usePracticeStore()
    store.begin(TOPIC)
    await store.say(AUDIO)
    expect(store.canWrapUp).toBe(true)
    await store.wrapUp()
    expect(backend.calls[backend.calls.length - 1]).toBe('/conversations/7/review')
    expect(store.review).toEqual(REVIEW)
    expect(store.phase).toBe('idle')
    // It is written once.
    expect(store.canWrapUp).toBe(false)
  })

  it('reports a review that could not be written, so it can be asked for again', async () => {
    const backend = fakeBackend({ ...TURN, '/conversations/7/review': [502, { detail: 'No model is configured.' }] })
    const store = usePracticeStore()
    store.begin(TOPIC)
    await store.say(AUDIO)
    await store.wrapUp()
    expect(store.review).toBeNull()
    expect(store.error).toContain('No model is configured.')
    expect(store.canWrapUp).toBe(true)

    backend.replies['/conversations/7/review'] = [200, REVIEW]
    await store.wrapUp()
    expect(store.review).toEqual(REVIEW)
    expect(store.error).toBe('')
  })

  it('drops the review when the learner says more, and when the conversation is restarted', async () => {
    fakeBackend({ ...TURN, '/conversations/7/review': [200, REVIEW] })
    const store = usePracticeStore()
    store.begin(TOPIC)
    await store.say(AUDIO)
    await store.wrapUp()
    await store.say(AUDIO)
    expect(store.review).toBeNull()
    expect(store.canWrapUp).toBe(true)

    await store.wrapUp()
    store.begin(TOPIC)
    expect(store.review).toBeNull()
  })

  it('ignores a review that arrives after the conversation was restarted', async () => {
    fakeBackend({ ...TURN, '/conversations/7/review': [200, REVIEW] })
    const store = usePracticeStore()
    store.begin(TOPIC)
    await store.say(AUDIO)
    const pending = store.wrapUp()
    store.begin(TOPIC)
    await pending
    expect(store.review).toBeNull()
    expect(store.phase).toBe('idle')
  })

  it('sends what the learner wrote, without transcribing or measuring anything', async () => {
    const backend = fakeBackend({ '/conversations/7/reply': [200, { reply: 'Nice! Who with?', correction: CORRECTION }] })
    const store = usePracticeStore()
    store.begin(TOPIC, null, 'writing')
    expect(await store.write('  I go to\nthe beach. ')).toBe('Nice! Who with?')
    // One line of the conversation, as each is told to the partner.
    expect(store.messages.slice(1)).toEqual([
      { role: 'learner', text: 'I go to the beach.', correction: CORRECTION, delivery: null },
      { role: 'tutor', text: 'Nice! Who with?' },
    ])
    expect(backend.calls).toEqual(['/conversations', '/conversations/7/messages', '/conversations/7/reply'])
    expect(backend.sent['/conversations']).toEqual({ topic_id: 1, mode: 'writing' })
    expect(backend.sent['/conversations/7/messages']).toEqual({ text: 'I go to the beach.', delivery: null })
  })

  it('sends nothing empty, and nothing more while the reply to the last line is missing', async () => {
    const backend = fakeBackend({ '/conversations/7/reply': [502, { detail: 'No model is configured.' }] })
    const store = usePracticeStore()
    store.begin(TOPIC, null, 'writing')
    expect(await store.write('  ')).toBeNull()
    expect(backend.calls).toEqual([])
    await store.write('Hello.')
    await store.write('Hello?')
    expect(store.messages.map((m) => m.text)).toEqual([TOPIC.opener, 'Hello.'])
  })

  it('is under way once the learner has said something, when the mode has to stay', async () => {
    fakeBackend({ '/conversations/7/reply': [200, { reply: 'Nice!', correction: null }] })
    const store = usePracticeStore()
    store.begin(TOPIC, null, 'writing')
    expect(store.underWay).toBe(false)
    await store.write('Hello.')
    expect(store.underWay).toBe(true)
    store.begin(TOPIC)
    expect(store.underWay).toBe(false)
    expect(store.mode).toBe('speaking')
  })

  const SAVED: SavedConversation = {
    id: 7,
    language: 'en',
    topic_id: 1,
    title: 'Small talk',
    situation: 'A relaxed chat.',
    started_at: '2026-12-20T10:00:00Z',
    mode: 'writing',
    level: null,
    background: null,
    review: null,
    messages: [
      { role: 'tutor', text: 'How has your week been?', correction: null, delivery: null },
      { role: 'learner', text: 'I go to the beach.', correction: CORRECTION, delivery: null },
      { role: 'tutor', text: 'Nice! Who with?', correction: null, delivery: null },
    ],
  }

  it('goes on with a saved conversation, in the mode it was held in', async () => {
    const backend = fakeBackend({ '/conversations/7/reply': [200, { reply: 'Great!', correction: null }] })
    const store = usePracticeStore()
    store.resume(SAVED, TOPIC)
    expect(store.messages.map((m) => m.text)).toEqual(['How has your week been?', 'I go to the beach.', 'Nice! Who with?'])
    expect(store.messages[1].correction).toEqual(CORRECTION)
    expect([store.mode, store.underWay, store.canWrapUp]).toEqual(['writing', true, true])
    expect(await store.write('With my friend.')).toBe('Great!')
    // The lines go into the same conversation: no other is started.
    expect(backend.calls).toEqual(['/conversations/7/messages', '/conversations/7/reply'])
  })

  it('shows the summary of a saved conversation until more is said', async () => {
    fakeBackend({ '/conversations/7/reply': [200, { reply: 'Great!', correction: null }] })
    const store = usePracticeStore()
    store.resume({ ...SAVED, review: REVIEW }, TOPIC)
    expect(store.review).toEqual(REVIEW)
    expect(store.canWrapUp).toBe(false)
    await store.write('With my friend.')
    expect(store.review).toBeNull()
    expect(store.canWrapUp).toBe(true)
  })

  it('asks for the reply that a saved conversation is still missing', async () => {
    const backend = fakeBackend({ '/conversations/7/reply': [200, { reply: 'Nice!', correction: null }] })
    const store = usePracticeStore()
    store.resume({ ...SAVED, messages: SAVED.messages.slice(0, 2) }, TOPIC)
    expect(store.awaitingReply).toBe(true)
    expect(await store.requestReply()).toBe('Nice!')
    expect(backend.calls).toEqual(['/conversations/7/reply'])
  })

  it('goes on with a conversation whose topic has been removed', async () => {
    fakeBackend({ '/conversations/7/reply': [200, { reply: 'Great!', correction: null }] })
    const store = usePracticeStore()
    store.resume({ ...SAVED, topic_id: null, background: 'A summary.' }, null)
    expect(store.topic).toMatchObject({ title: 'Small talk', situation: 'A relaxed chat.', background: 'A summary.' })
    expect(await store.write('With my friend.')).toBe('Great!')
  })

  it('shows the card of a task of the exam again, at the level the conversation is held at', () => {
    const store = usePracticeStore()
    store.resume({ ...SAVED, level: 'B1' }, EXAM_TOPIC)
    expect(store.level).toBe('B1')
    expect(store.card).toEqual({ kind: 'points', lines: ['Ideas', 'a gym'] })
  })
})
