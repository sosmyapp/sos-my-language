import { defineStore } from 'pinia'
import { isNative, updateStep } from '../native'

interface Offer {
  version: string
  /** The release's page, which says what changed. */
  notes: string
}

// Bumped for every download, so that one put off no longer says how it ended.
let download = 0

/** A newer version of the Android app, which the app downloads and Android installs. For the
 * desktop app and a browser, see `checkForUpdate` in version.ts. */
export const useUpdateStore = defineStore('update', {
  state: () => ({
    status: 'idle' as 'idle' | 'checking' | 'latest' | 'uncheckable' | 'offered' | 'downloading' | 'installing' | 'failed',
    offer: null as Offer | null,
    /** Whether the offer is to be shown in a dialog; not once it was put off. */
    shown: false,
    /** How much is downloaded, in percent. */
    progress: 0,
    /** Why an update could not be looked for. */
    error: '',
  }),
  actions: {
    /** Looks for a newer version; `asked` when the learner asked, rather than as the app opens. */
    async check({ asked = false } = {}) {
      if (!isNative() || this.status === 'checking' || this.status === 'downloading') return
      this.status = 'checking'
      this.error = ''
      try {
        const answer = await updateStep('check')
        if (!answer.ok) throw new Error(`HTTP ${answer.status}`)
        const { version, notes } = (await answer.json()) as Partial<Offer>
        this.offer = version && notes ? { version, notes } : null
        // Asked for in Settings, it is offered there.
        this.shown = !!this.offer && !asked
        this.status = this.offer ? 'offered' : 'latest'
      } catch (e) {
        this.error = e instanceof Error ? e.message : String(e)
        this.status = 'uncheckable'
      }
    },
    async install() {
      if (this.status === 'downloading') return
      const mine = ++download
      this.status = 'downloading'
      this.progress = 0
      // Called by the app while it downloads.
      window.sosProgress = (percent) => (this.progress = percent)
      const answer = await updateStep('install')
      if (mine === download) this.status = answer.ok ? 'installing' : 'failed'
    },
    /** Puts the update off until the app is opened again, or looked for in Settings. */
    later() {
      if (this.status === 'downloading') void updateStep('cancel')
      download++
      this.status = 'offered'
      this.shown = false
    },
  },
})
