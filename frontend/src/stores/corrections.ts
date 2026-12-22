import { defineStore } from 'pinia'
import { transcribe, type Spoken } from '../transcribe'
import type { RouteLocationRaw } from 'vue-router'
import { api } from '../api'
import { t } from '../i18n'
import type { CorrectionKind, Mode, SavedCorrection } from '../types'
import { useSettingsStore } from './settings'

/** A word the learner wrote and whether it is right; an empty one stands where words are missing. */
export interface Piece {
  text: string
  right: boolean
  /** The words missing there. */
  missing: string
}

/** How the last try at saying or writing a correction's better sentence went. */
export interface Try {
  /** What was heard, or written. */
  heard: string
  matched: boolean
  /** Words of the better sentence that were not heard. */
  missing: string[]
  /** In writing: the words written, when they are not all right. */
  marked?: Piece[]
}

interface Checked {
  matched: boolean
  missing: string[]
  marked?: Piece[]
  practiced: number
}

/** Where a correction comes from: its conversation, its pattern, or its sentence in a video;
 * null for a sentence of a video since deleted. */
export function source(c: SavedCorrection): RouteLocationRaw | null {
  if (c.pattern_id !== null) return { name: 'pattern', params: { id: c.pattern_id } }
  if (c.video !== null) return { name: 'video', params: { id: c.video }, query: { line: c.position ?? 0 } }
  if (c.conversation_id !== null) return { name: 'conversation', params: { id: c.conversation_id } }
  return null
}

/** An explanation as it is shown while the answer is hidden: where it quotes the whole answer, it
 * would give it away. An answer of a word or two is left, as the explanation is about that. */
export function withoutAnswer(explanation: string, answer: string): string {
  const bare = answer.trim().replace(/[.!?。]+$/, '')
  if (bare.split(/\s+/).length < 3) return explanation
  return explanation.replaceAll(answer.trim(), '＿＿＿').replaceAll(bare, '＿＿＿')
}

/** The corrections of all saved conversations, practised by saying the better sentence aloud or by writing it. */
export const useCorrectionsStore = defineStore('corrections', {
  state: () => ({
    items: [] as SavedCorrection[],
    loading: true,
    error: '',
    // The correction whose recording is being transcribed and checked.
    checking: null as string | null,
    // The last try of this visit, by correction id.
    results: {} as Record<string, Try>,
    // The tab shown: the expressions, or the sentences of videos.
    kind: 'expression' as CorrectionKind,
  }),
  getters: {
    /** Expressions are said or written, as the learner chose; the sentences of videos are said. */
    modeOf: () => (kind: CorrectionKind): Mode => (kind === 'shadowing' ? 'speaking' : useSettingsStore().mode),
    mode(): Mode {
      return this.modeOf(this.kind)
    },
    /** How often the better sentence was said right, or in writing: written right. */
    times() {
      return (c: SavedCorrection): number => (this.modeOf(c.kind) === 'writing' ? c.written : c.practiced)
    },
    /** The corrections of the tab shown. */
    ofKind: (state) => state.items.filter((c) => c.kind === state.kind),
    /** How many corrections of the tab shown have never been said, or written, right. */
    remaining(): number {
      return this.ofKind.filter((c) => this.times(c) === 0).length
    },
    /** How many of each kind have never been said, or written, right. */
    left(state): Record<CorrectionKind, number> {
      const left = { expression: 0, shadowing: 0 }
      for (const c of state.items) if (this.times(c) === 0) left[c.kind]++
      return left
    },
  },
  actions: {
    async load() {
      this.loading = true
      this.error = ''
      try {
        this.items = await api<SavedCorrection[]>('/corrections')
        // Open on a tab with something in it.
        const other = this.kind === 'expression' ? 'shadowing' : 'expression'
        if (!this.ofKind.length && this.items.some((c) => c.kind === other)) this.kind = other
      } catch (e) {
        this.error = (e as Error).message
      } finally {
        this.loading = false
      }
    },

    async check(id: string, heard: string, said: string) {
      const item = this.items.find((c) => c.id === id)
      const mode = item ? this.modeOf(item.kind) : this.mode
      const checked = await api<Checked>(`/corrections/${id}/attempts`, { method: 'POST', json: { text: said, mode } })
      this.results[id] = { heard, matched: checked.matched, missing: checked.missing }
      if (mode === 'writing') this.results[id].marked = checked.marked
      if (item) item[mode === 'writing' ? 'written' : 'practiced'] = checked.practiced
    },

    /** Transcribes a try at the better sentence and checks it. */
    async attempt(id: string, audio: Spoken) {
      this.error = ''
      this.checking = id
      try {
        const { text } = await transcribe(audio)
        if (!text) this.error = t('common.noSpeech')
        else await this.check(id, text, text)
      } catch (e) {
        this.error = (e as Error).message
      } finally {
        this.checking = null
      }
    },

    /** Checks the better sentence as the learner wrote it. */
    async write(id: string, text: string) {
      const written = text.trim()
      if (!written) return
      this.error = ''
      this.checking = id
      try {
        await this.check(id, written, written)
      } catch (e) {
        this.error = (e as Error).message
      } finally {
        this.checking = null
      }
    },

    /** Counts the last try although it was heard differently (speech recognition gets words wrong
     * too) or written differently (there can be another right way to put it). */
    async countAnyway(id: string) {
      const item = this.items.find((c) => c.id === id)
      if (!item) return
      this.error = ''
      try {
        await this.check(id, this.results[id]?.heard ?? '', item.improved)
      } catch (e) {
        this.error = (e as Error).message
      }
    },

    /** Takes a correction off the list. */
    async remove(id: string) {
      this.error = ''
      try {
        await api(`/corrections/${id}`, { method: 'DELETE' })
        this.items = this.items.filter((c) => c.id !== id)
        delete this.results[id]
      } catch (e) {
        this.error = (e as Error).message
      }
    },
  },
})
