import { afterEach, expect, it, vi } from 'vitest'
import { saveFile } from './saveFile'

afterEach(() => vi.unstubAllGlobals())

it('has the Android app ask where to save a file', () => {
  const postMessage = vi.fn()
  vi.stubGlobal('window', { sosNative: { postMessage, onmessage: null } })
  saveFile('backup.json', '{}', 'application/json')
  expect(JSON.parse(postMessage.mock.calls[0][0])).toMatchObject({
    save: { name: 'backup.json', text: '{}', type: 'application/json' },
  })
})
