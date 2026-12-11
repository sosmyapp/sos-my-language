/** The version of the app, and whether a newer one has been released. */

/** The version the app was built as, from package.json (the same in every part of the app). */
export const APP_VERSION: string = __APP_VERSION__

const LATEST_RELEASE = 'https://api.github.com/repos/sosmyapp/sos-my-language/releases/latest'

const numbers = (version: string) => {
  const match = /^v?(\d+)\.(\d+)\.(\d+)$/.exec(version.trim())
  return match ? match.slice(1).map(Number) : null
}

/** Whether `candidate` is a later version than `current`; false when either is not x.y.z. */
export function isNewer(candidate: string, current: string): boolean {
  const [a, b] = [numbers(candidate), numbers(current)]
  if (!a || !b) return false
  const at = a.findIndex((n, i) => n !== b[i])
  return at >= 0 && a[at] > b[at]
}

export interface Release {
  version: string
  /** The page to download it from. */
  url: string
}

/** The latest release when it is newer than this app; null when this one is the latest. */
export async function checkForUpdate(): Promise<Release | null> {
  const response = await fetch(LATEST_RELEASE, { headers: { Accept: 'application/vnd.github+json' } })
  if (!response.ok) throw new Error(`GitHub answered ${response.status}`)
  const release = (await response.json()) as { tag_name?: string; html_url?: string }
  const tag = release.tag_name ?? ''
  if (!isNewer(tag, APP_VERSION) || !release.html_url) return null
  return { version: tag.replace(/^v/, ''), url: release.html_url }
}
