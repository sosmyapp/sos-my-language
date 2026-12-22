import { defineStore } from 'pinia'
import { api } from '../api'
import type { SavedVideoLine } from '../types'
import type { Piece } from './corrections'

interface Dictated {
  matched: boolean
  /** The share of the sentence that is right, 0-100. */
  accuracy: number
  /** The words written, when they are not all right. */
  marked: Piece[]
  written: number
  best_written: number
}

/** Dictation: writing a sentence of a video down as it is heard. */
export const useDictationStore = defineStore('dictation', {
  state: () => ({
    // The last try, and the sentence it was for.
    result: null as ({ line: number } & Pick<Dictated, 'matched' | 'accuracy' | 'marked'>) | null,
    // The sentences no longer hidden: written right, or shown on request.
    shown: new Set<number>(),
    checking: false,
    error: '',
  }),
  actions: {
    /** Hides a sentence, to be written. */
    start(line: number) {
      this.shown.delete(line)
      this.result = null
      this.error = ''
    },

    /** Compares what was written with the sentence. */
    async check(line: SavedVideoLine, text: string) {
      const written = text.trim()
      if (!written) return
      this.error = ''
      this.checking = true
      try {
        const checked = await api<Dictated>(`/video-lines/${line.id}/dictations`, { method: 'POST', json: { text: written } })
        this.result = { line: line.id, matched: checked.matched, accuracy: checked.accuracy, marked: checked.marked }
        if (checked.matched) this.shown.add(line.id)
        line.written = checked.written
        line.best_written = checked.best_written
      } catch (e) {
        this.error = (e as Error).message
      } finally {
        this.checking = false
      }
    },

    clear() {
      this.shown.clear()
      this.result = null
      this.error = ''
    },
  },
})
