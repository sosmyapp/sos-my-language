import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import type { Reading, Writing } from '../types'
import { useBackupStore } from './backup'
import { usePatternsStore } from './patterns'
import { useReadingsStore } from './readings'
import { useSettingsStore } from './settings'
import { useWritingsStore } from './writings'

const saveFile = vi.hoisted(() => vi.fn())
vi.mock('../saveFile', () => ({ saveFile }))

const ADDED = { conversations: 1, videos: 2, readings: 3, writings: 4, words: 5 }
const SETTINGS = { feedback_language: 'English', theme: 'sos-night', level: 'B2', mode: 'writing' }

function backend(status = 200, body: unknown = ADDED) {
  const fetchMock = vi.fn(async (url: string, _init?: RequestInit) =>
    url === '/api/settings' ? new Response(JSON.stringify(SETTINGS)) : new Response(JSON.stringify(body), { status }),
  )
  vi.stubGlobal('fetch', fetchMock)
  return fetchMock
}

beforeEach(() => {
  saveFile.mockClear()
  vi.stubGlobal('navigator', { language: 'en-US' })
  setActivePinia(createPinia())
})
afterEach(() => vi.unstubAllGlobals())

describe('making a backup', () => {
  it('saves what the backend keeps as a file', async () => {
    backend(200, { format: 'sos-my-language-backup', version: 1 })
    await useBackupStore().save()
    const [name, text, type] = saveFile.mock.calls[0]
    expect(name).toBe('sos-my-language-backup.json')
    expect(JSON.parse(text)).toEqual({ format: 'sos-my-language-backup', version: 1 })
    expect(type).toBe('application/json')
  })

  it('saves nothing when the backend fails, and says so', async () => {
    backend(500, { detail: 'disk full' })
    const store = useBackupStore()
    await store.save()
    expect(saveFile).not.toHaveBeenCalled()
    expect(store.error).toBe('disk full')
    expect(store.busy).toBe(false)
  })
})

describe('restoring a backup', () => {
  it('sends the file and shows what it added', async () => {
    const fetchMock = backend()
    const store = useBackupStore()
    await store.restore('{"version":1}', false)
    expect(fetchMock).toHaveBeenCalledTimes(1)
    expect(fetchMock.mock.calls[0][0]).toBe('/api/backup')
    expect(JSON.parse(fetchMock.mock.calls[0][1]!.body as string)).toEqual({ text: '{"version":1}', settings: false })
    expect(store.added).toEqual(ADDED)
    expect(store.busy).toBe(false)
  })

  it('takes over the settings when asked to', async () => {
    backend()
    await useBackupStore().restore('{}', true)
    expect(useSettingsStore().theme).toBe('sos-night')
  })

  it('has what was open read again, so that an old draft is not saved over the new one', async () => {
    backend()
    useWritingsStore().current = { id: 1, text: 'Dear' } as Writing
    useReadingsStore().current = { id: 1 } as Reading
    usePatternsStore().loaded = true
    await useBackupStore().restore('{}', false)
    expect(useWritingsStore().current).toBeNull()
    expect(useReadingsStore().current).toBeNull()
    expect(usePatternsStore().loaded).toBe(false)
  })

  it.each([
    ['Not a backup of this app.', 'This file is not a backup of SOS My Language.'],
    ['This backup was made by a newer version of the app.', 'This backup was made by a newer version of the app. Update the app, then import it again.'],
    ['disk full', 'Could not import the backup: disk full'],
  ])('says why when the backend answers "%s"', async (detail, shown) => {
    backend(422, { detail })
    const store = useBackupStore()
    await store.restore('{}', false)
    expect(store.error).toBe(shown)
    expect(store.added).toBeNull()
    expect(store.busy).toBe(false)
  })
})
