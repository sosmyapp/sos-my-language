import { afterEach, describe, expect, it, vi } from 'vitest'
import pkg from '../package.json'
import { APP_VERSION, checkForUpdate, isNewer } from './version'

afterEach(() => vi.unstubAllGlobals())

const release = (tag: string) => vi.fn(async () => new Response(JSON.stringify({ tag_name: tag, html_url: `https://github.com/x/releases/tag/${tag}` })))

describe('version', () => {
  it('is the version the app was built as', () => {
    expect(APP_VERSION).toBe(pkg.version)
  })

  it('tells a newer version by its numbers, not its text', () => {
    expect(isNewer('0.10.0', '0.9.9')).toBe(true)
    expect(isNewer('v1.0.0', '0.12.3')).toBe(true)
    expect(isNewer('0.11.0', '0.11.0')).toBe(false)
    expect(isNewer('0.10.9', '0.11.0')).toBe(false)
    expect(isNewer('nightly', '0.11.0')).toBe(false)
  })

  it('finds a newer release with the page to download it from', async () => {
    vi.stubGlobal('fetch', release('v99.0.0'))
    expect(await checkForUpdate()).toEqual({ version: '99.0.0', url: 'https://github.com/x/releases/tag/v99.0.0' })
  })

  it('finds nothing when the latest release is this one', async () => {
    vi.stubGlobal('fetch', release(`v${pkg.version}`))
    expect(await checkForUpdate()).toBeNull()
  })

  it('says why it could not check', async () => {
    vi.stubGlobal('fetch', vi.fn(async () => new Response('{}', { status: 403 })))
    await expect(checkForUpdate()).rejects.toThrow('403')
  })
})
