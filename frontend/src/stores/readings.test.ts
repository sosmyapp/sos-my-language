import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import type { Reading, ReadingSummary } from '../types'
import { useReadingsStore } from './readings'

const KEPT: ReadingSummary = {
  id: 1,
  title: 'A Morning at the Market',
  topic: 'A market on Saturday',
  level: 'A2',
  created_at: '2026-12-09T10:00:00Z',
}
const WRITTEN: Reading = {
  id: 2,
  title: 'A Walk in the Park',
  topic: 'A walk in the park',
  level: 'B1',
  created_at: '2026-12-09T11:00:00Z',
  paragraphs: [[{ id: 21, text: 'The park is quiet in the morning.' }]],
  words: ['quiet'],
}

// Answers each "METHOD path" with the prepared [status, body], and records the JSON sent.
function fakeBackend(replies: Record<string, [number, unknown]>) {
  const sent: Record<string, unknown> = {}
  vi.stubGlobal('fetch', async (url: string, init?: RequestInit) => {
    const call = `${init?.method ?? 'GET'} ${url.replace('/api', '')}`
    if (typeof init?.body === 'string') sent[call] = JSON.parse(init.body)
    const [status, body] = replies[call]
    return new Response(status === 204 ? null : JSON.stringify(body), { status })
  })
  return { sent }
}

beforeEach(() => setActivePinia(createPinia()))
afterEach(() => vi.unstubAllGlobals())

describe('readings', () => {
  it('loads the kept readings', async () => {
    fakeBackend({ 'GET /readings': [200, [KEPT]] })
    const store = useReadingsStore()
    await store.load()
    expect(store.readings).toEqual([KEPT])
    expect(store.loading).toBe(false)
  })

  it('writes a reading on a topic at a level and lists it first', async () => {
    const backend = fakeBackend({ 'GET /readings': [200, [KEPT]], 'POST /readings': [201, WRITTEN] })
    const store = useReadingsStore()
    await store.load()
    expect(await store.write(' A walk in the park ', 'B1')).toEqual(WRITTEN)
    expect(backend.sent['POST /readings']).toEqual({ topic: 'A walk in the park', level: 'B1' })
    expect(store.readings.map((r) => r.id)).toEqual([2, 1])
    const { paragraphs: _paragraphs, words: _words, ...summary } = WRITTEN
    expect(store.readings[0]).toEqual(summary)
  })

  it('says why a reading could not be written', async () => {
    fakeBackend({ 'POST /readings': [502, { detail: 'Could not write the text: busy' }] })
    const store = useReadingsStore()
    expect(await store.write('Cats', 'A1')).toBeNull()
    expect(store.writeError).toBe('Could not write the text: busy')
    expect(store.writing).toBe(false)
  })

  it('suggests topics for a level', async () => {
    const backend = fakeBackend({ 'POST /readings/suggestions': [200, { topics: ['Cats', 'Trains'] }] })
    const store = useReadingsStore()
    await store.suggest('A2')
    expect(store.suggestions).toEqual(['Cats', 'Trains'])
    expect(backend.sent['POST /readings/suggestions']).toEqual({ level: 'A2' })
  })

  it('says why no topics could be suggested', async () => {
    fakeBackend({ 'POST /readings/suggestions': [502, { detail: 'busy' }] })
    const store = useReadingsStore()
    await store.suggest('A2')
    expect(store.suggestions).toEqual([])
    expect(store.suggestError).toBe('busy')
  })

  it('opens a reading', async () => {
    fakeBackend({ 'GET /readings/2': [200, WRITTEN] })
    const store = useReadingsStore()
    await store.open(2)
    expect(store.current).toEqual(WRITTEN)
  })

  it('says why a reading could not be opened', async () => {
    fakeBackend({ 'GET /readings/9': [404, { detail: 'No such reading.' }] })
    const store = useReadingsStore()
    await store.open(9)
    expect(store.current).toBeNull()
    expect(store.openError).toBe('No such reading.')
  })

  it('deletes a reading', async () => {
    fakeBackend({ 'GET /readings': [200, [KEPT]], 'DELETE /readings/1': [204, null] })
    const store = useReadingsStore()
    await store.load()
    expect(await store.remove(1)).toBe(true)
    expect(store.readings).toEqual([])
  })
})
