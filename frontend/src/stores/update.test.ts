import { createPinia, setActivePinia } from 'pinia'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import { useUpdateStore } from './update'

const FOUND = { current: '0.17.0', version: '0.18.0', notes: 'https://github.com/sosmyapp/sos-my-language/releases/tag/v0.18.0' }
const OFFER = { version: FOUND.version, notes: FOUND.notes }

// The Android app: answers what each step of an update is answered; a step without an answer waits.
function androidApp(answers: Partial<Record<string, { status: number; body?: object }>>) {
  const asked: string[] = []
  const held = new Map<string, () => void>()
  const port = {
    onmessage: null as ((event: { data: string }) => void) | null,
    postMessage(text: string) {
      const { id, update } = JSON.parse(text) as { id: number; update: string }
      asked.push(update)
      const answer = answers[update]
      const send = () =>
        port.onmessage?.({ data: JSON.stringify({ id, status: answer?.status ?? 204, body: JSON.stringify(answer?.body ?? {}) }) })
      if (answer) queueMicrotask(send)
      else held.set(update, send)
    },
  }
  vi.stubGlobal('window', { sosNative: port })
  return { asked, release: (update: string) => held.get(update)!() }
}

beforeEach(() => setActivePinia(createPinia()))
afterEach(() => vi.unstubAllGlobals())

describe('an update of the Android app', () => {
  it('is offered in a dialog when the app finds one as it opens', async () => {
    androidApp({ check: { status: 200, body: FOUND } })
    const store = useUpdateStore()
    await store.check()
    expect(store.offer).toEqual(OFFER)
    expect(store.shown).toBe(true)
  })

  it('looked for in Settings is offered there rather than in a dialog', async () => {
    androidApp({ check: { status: 200, body: FOUND } })
    const store = useUpdateStore()
    await store.check({ asked: true })
    expect(store.status).toBe('offered')
    expect(store.offer).toEqual(OFFER)
    expect(store.shown).toBe(false)
  })

  it('is not offered when there is none', async () => {
    androidApp({ check: { status: 200, body: { current: '0.18.0' } } })
    const store = useUpdateStore()
    await store.check()
    expect(store.offer).toBeNull()
    expect(store.shown).toBe(false)
    expect(store.status).toBe('latest')
  })

  it('that cannot be looked for is no offer', async () => {
    androidApp({ check: { status: 502 } })
    const store = useUpdateStore()
    await store.check()
    expect(store.shown).toBe(false)
    expect(store.status).toBe('uncheckable')
    expect(store.error).toBe('HTTP 502')
  })

  it('is not looked for outside the Android app', async () => {
    vi.stubGlobal('window', {})
    const store = useUpdateStore()
    await store.check()
    expect(store.status).toBe('idle')
  })

  it('tells how far its download is, then leaves the rest to the phone', async () => {
    const app = androidApp({ check: { status: 200, body: FOUND } })
    const store = useUpdateStore()
    await store.check()
    const done = store.install()
    expect(store.status).toBe('downloading')
    window.sosProgress!(42)
    expect(store.progress).toBe(42)
    app.release('install')
    await done
    expect(store.status).toBe('installing')
  })

  it('that fails can be tried again', async () => {
    androidApp({ check: { status: 200, body: FOUND }, install: { status: 502 } })
    const store = useUpdateStore()
    await store.check()
    await store.install()
    expect(store.status).toBe('failed')
    expect(store.shown).toBe(true)
  })

  it('put off while it is downloaded is cancelled', async () => {
    const app = androidApp({ check: { status: 200, body: FOUND }, cancel: { status: 204 } })
    const store = useUpdateStore()
    await store.check()
    const done = store.install()
    store.later()
    expect(app.asked).toEqual(['check', 'install', 'cancel'])
    app.release('install')
    await done
    expect(store.shown).toBe(false)
    expect(store.status).toBe('offered')
  })
})
