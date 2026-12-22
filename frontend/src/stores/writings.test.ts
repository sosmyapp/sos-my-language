import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import type { Writing } from '../types'
import { useWritingsStore } from './writings'

const DRAFT: Writing = {
  id: 1, title: 'A Party You Missed', level: 'B1', kind: 'An email', exam: 'Goethe-Zertifikat B1', part: 'Aufgabe 1', free: false,
  created_at: '2026-12-22T10:00:00Z', done: false, unit: 'words', least: 80, most: 80, minutes: 20,
  task: { title: 'A Party You Missed', instructions: ['Write.'], points: [], material: [], table: [], pictures: [], own: '' },
  text: '', feedback: null,
}
const NOTE = { verdict: 'met' as const, note: 'Good.' }
const DONE: Writing = {
  ...DRAFT, done: true, text: 'Hi Sam',
  feedback: { summary: 'Good.', points: [], structure: NOTE, style: NOTE, vocabulary: NOTE, grammar: NOTE, corrections: [], example: [] },
}

// Answers each "METHOD path" with the prepared [status, body], and records what was sent in order.
function fakeBackend(replies: Record<string, [number, unknown]>, wait: Record<string, Promise<void>> = {}) {
  const sent: [string, unknown][] = []
  vi.stubGlobal('fetch', async (url: string, init?: RequestInit) => {
    const call = `${init?.method ?? 'GET'} ${url.replace('/api', '')}`
    sent.push([call, typeof init?.body === 'string' ? JSON.parse(init.body) : undefined])
    await wait[call]
    const [status, body] = replies[call]
    return new Response(status === 204 ? null : JSON.stringify(body), { status })
  })
  return sent
}

beforeEach(() => setActivePinia(createPinia()))
afterEach(() => vi.unstubAllGlobals())

describe('writings', () => {
  it('loads the tasks of the exams and the texts kept', async () => {
    fakeBackend({ 'GET /writing-tasks': [200, { unit: 'characters', levels: [] }], 'GET /writings': [200, [DRAFT]] })
    const store = useWritingsStore()
    await store.load()
    expect([store.unit, store.writings.length, store.loading]).toEqual(['characters', 1, false])
  })

  it('has a task made and opens it', async () => {
    const sent = fakeBackend({ 'POST /writings': [201, DRAFT] })
    const store = useWritingsStore()
    expect(await store.make('B1', 0, ' a party ')).toEqual(DRAFT)
    expect(sent).toEqual([['POST /writings', { level: 'B1', task: 0, free: false, topic: 'a party' }]])
    expect(store.current).toEqual(DRAFT)
  })

  it('has an idea for free writing made', async () => {
    const sent = fakeBackend({ 'POST /writings': [201, { ...DRAFT, free: true }] })
    const store = useWritingsStore()
    store.scope = 'free'
    await store.make('B1', 2, '')
    expect(sent).toEqual([['POST /writings', { level: 'B1', task: 2, free: true, topic: '' }]])
  })

  it('suggests other topics each time', async () => {
    const sent = fakeBackend({ 'POST /writings/suggestions': [200, { topics: ['Rain', 'Tea'] }] })
    const store = useWritingsStore()
    await store.suggest('A2', 0)
    expect([store.suggestions, store.suggesting]).toEqual([['Rain', 'Tea'], false])
    await store.suggest('A2', 0)
    expect(sent.map(([, body]) => body)).toEqual([
      { level: 'A2', task: 0, shown: [] },
      { level: 'A2', task: 0, shown: ['Rain', 'Tea'] },
    ])
  })

  it('says why topics could not be suggested', async () => {
    fakeBackend({ 'POST /writings/suggestions': [502, { detail: 'busy' }] })
    const store = useWritingsStore()
    await store.suggest('A2', 0)
    expect([store.suggestions, store.suggestError, store.suggesting]).toEqual([[], 'busy', false])
  })

  it('says why a task could not be made', async () => {
    fakeBackend({ 'POST /writings': [502, { detail: 'Could not make a task: busy' }] })
    const store = useWritingsStore()
    expect(await store.make('B1', 0, '')).toBeNull()
    expect([store.makeError, store.making]).toEqual(['Could not make a task: busy', false])
  })

  it('saves drafts one after another', async () => {
    let release = () => {}
    const sent = fakeBackend(
      { 'PUT /writings/1': [204, null] },
      { 'PUT /writings/1': new Promise((resolve) => (release = resolve)) },
    )
    const store = useWritingsStore()
    store.current = { ...DRAFT }
    const both = Promise.all([store.save(1, 'Hi'), store.save(1, 'Hi Sam')])
    await new Promise((resolve) => setTimeout(resolve))
    expect(sent.length).toBe(1)
    expect(store.current.text).toBe('Hi Sam')
    release()
    expect(await both).toEqual([true, true])
    expect(sent.map(([, body]) => body)).toEqual([{ text: 'Hi' }, { text: 'Hi Sam' }])
  })

  it('goes on saving after a draft could not be saved', async () => {
    const replies: Record<string, [number, unknown]> = { 'PUT /writings/1': [500, { detail: 'Disk full' }] }
    fakeBackend(replies)
    const store = useWritingsStore()
    expect(await store.save(1, 'Hi')).toBe(false)
    expect(store.saveError).toBe('Disk full')
    replies['PUT /writings/1'] = [204, null]
    expect(await store.save(1, 'Hi')).toBe(true)
    expect(store.saveError).toBe('')
  })

  it('shows the feedback on a text handed in', async () => {
    fakeBackend({ 'POST /writings/1/feedback': [200, DONE] })
    const store = useWritingsStore()
    store.current = { ...DRAFT }
    store.writings = [{ ...DRAFT }]
    await store.handIn(1, 'Hi Sam')
    expect(store.current).toEqual(DONE)
    expect([store.writings[0].done, store.checking]).toEqual([true, null])
  })

  it('keeps the text when the feedback fails', async () => {
    fakeBackend({ 'POST /writings/1/feedback': [502, { detail: 'busy' }] })
    const store = useWritingsStore()
    store.current = { ...DRAFT }
    await store.handIn(1, 'Hi Sam')
    expect([store.current.text, store.checkError, store.checking]).toEqual(['Hi Sam', 'busy', null])
  })
})
