import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import type { SavedVideoLine } from '../types'
import { useDictationStore } from './dictation'

const MARKED = [
  { text: 'Truth', right: true, missing: '' },
  { text: 'bee', right: false, missing: '' },
]
const WRONG = { matched: false, accuracy: 33, marked: MARKED, written: 1, best_written: 33 }
const RIGHT = { matched: true, accuracy: 100, marked: [], written: 2, best_written: 100 }
const line = (): SavedVideoLine => ({
  id: 11, start: 1, end: 2, text: 'Truth be told.', shadowed: 0, best: null, written: 0, best_written: null,
})

function fakeBackend(status: number, body: unknown) {
  const sent: [string, unknown][] = []
  vi.stubGlobal('fetch', async (url: string, init?: RequestInit) => {
    sent.push([url.replace('/api', ''), JSON.parse(init?.body as string)])
    return new Response(JSON.stringify(body), { status })
  })
  return sent
}

beforeEach(() => setActivePinia(createPinia()))
afterEach(() => vi.unstubAllGlobals())

describe('dictation', () => {
  it('has what was written checked, and keeps the sentence hidden while it is wrong', async () => {
    const sent = fakeBackend(200, WRONG)
    const store = useDictationStore()
    const written = line()
    await store.check(written, ' Truth bee ')
    expect(sent).toEqual([['/video-lines/11/dictations', { text: 'Truth bee' }]])
    expect(store.result).toEqual({ line: 11, matched: false, accuracy: 33, marked: MARKED })
    expect([written.written, written.best_written]).toEqual([1, 33])
    expect(store.shown.has(11)).toBe(false)
    expect(store.checking).toBe(false)
  })

  it('shows the sentence once it was written right', async () => {
    fakeBackend(200, RIGHT)
    const store = useDictationStore()
    await store.check(line(), 'truth be told')
    expect(store.shown.has(11)).toBe(true)
  })

  it('hides the sentence again to write it once more', async () => {
    fakeBackend(200, RIGHT)
    const store = useDictationStore()
    await store.check(line(), 'truth be told')
    store.start(11)
    expect(store.shown.has(11)).toBe(false)
    expect(store.result).toBeNull()
  })

  it('sends nothing when nothing was written', async () => {
    const sent = fakeBackend(200, RIGHT)
    await useDictationStore().check(line(), '  ')
    expect(sent).toEqual([])
  })

  it('reports what could not be checked', async () => {
    fakeBackend(500, { detail: 'The disk is full.' })
    const store = useDictationStore()
    await store.check(line(), 'Truth')
    expect(store.error).toContain('The disk is full.')
    expect(store.checking).toBe(false)
  })
})
