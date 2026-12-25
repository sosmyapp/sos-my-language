import { defineStore } from 'pinia'
import { api } from '../api'
import { t } from '../i18n'
import { saveFile } from '../saveFile'
import { usePatternsStore } from './patterns'
import { useReadingsStore } from './readings'
import { useSettingsStore } from './settings'
import { useWritingsStore } from './writings'

/** How much a backup added to what was kept here. */
interface Added {
  conversations: number
  videos: number
  readings: number
  writings: number
  words: number
}

/** What the backend's answers to a file it refuses mean to the learner. */
function refusal(detail: string): string {
  if (detail === 'Not a backup of this app.') return t('backup.invalid')
  if (detail === 'This backup was made by a newer version of the app.') return t('backup.newer')
  return t('backup.failed', { error: detail })
}

/** Moving everything the learner keeps to another device, in a file. */
export const useBackupStore = defineStore('backup', {
  state: () => ({
    busy: false,
    // What the last restoring added; null when there is nothing to say.
    added: null as Added | null,
    error: '',
  }),
  actions: {
    async run(work: () => Promise<void>, explain: (detail: string) => string) {
      if (this.busy) return
      this.added = null
      this.error = ''
      this.busy = true
      try {
        await work()
      } catch (e) {
        this.error = explain((e as Error).message)
      } finally {
        this.busy = false
      }
    },
    /** Saves everything kept here as a file. */
    async save() {
      await this.run(
        async () => saveFile('sos-my-language-backup.json', JSON.stringify(await api<object>('/backup')), 'application/json'),
        (detail) => detail,
      )
    },
    /** Adds what a backup file holds to what is kept here. */
    async restore(text: string, settings: boolean) {
      await this.run(async () => {
        const added = await api<Added>('/backup', { method: 'POST', json: { text, settings } })
        // The lists are read as their pages open; what was open is not, and may be old now.
        useWritingsStore().current = null
        useReadingsStore().current = null
        usePatternsStore().loaded = false
        if (settings) await useSettingsStore().load()
        this.added = added
      }, refusal)
    },
  },
})
