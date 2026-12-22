import { defineStore } from 'pinia'
import { api } from '../api'
import { t } from '../i18n'
import { transcribe, type Spoken } from '../transcribe'
import type { Exercise, Mode, PatternStatus } from '../types'
import { usePatternsStore } from './patterns'

/** How the last try at the current sentence went. */
export interface DrillTry {
  /** What was heard or written; empty when the answer was asked for instead. */
  heard: string
  correct: boolean
  improved: string
  explanation: string | null
}

type DrillPhase = 'loading' | 'idle' | 'transcribing' | 'checking' | 'done'

/** One round of a sentence pattern: a few sentences shown in the learner's language, said or written in the language practised. */
export const useDrillStore = defineStore('drill', {
  state: () => ({
    pattern: null as PatternStatus | null,
    // Whether the sentences are said or written; one round is all the one or all the other.
    mode: 'speaking' as Mode,
    note: '',
    items: [] as Exercise[],
    index: 0,
    // Whether each sentence was right at the first try; null while it was not tried.
    firstTries: [] as (boolean | null)[],
    last: null as DrillTry | null,
    phase: 'idle' as DrillPhase,
    error: '',
    // Bumped by start(), so a slow answer of an abandoned round is ignored.
    round: 0,
  }),
  getters: {
    current: (state): Exercise | null => state.items[state.index] ?? null,
    score: (state): number => state.firstTries.filter(Boolean).length,
    /** A sentence was tried and the round is not finished: its mode can no longer change. */
    underWay: (state): boolean =>
      state.phase === 'transcribing' || state.phase === 'checking' || (state.phase !== 'done' && state.firstTries.some((t) => t !== null)),
  },
  actions: {
    /** Gets new sentences for the pattern and starts at the first. */
    async start(pattern: PatternStatus, mode: Mode = 'speaking') {
      const round = ++this.round
      Object.assign(this, { pattern, mode, note: '', items: [], index: 0, firstTries: [], last: null, error: '' })
      this.phase = 'loading'
      try {
        const written = await api<{ note: string; items: Exercise[] }>(`/patterns/${pattern.id}/exercises`, { method: 'POST' })
        if (round !== this.round) return
        this.note = written.note
        this.items = written.items
        this.firstTries = written.items.map(() => null)
      } catch (e) {
        if (round === this.round) this.error = (e as Error).message
      } finally {
        if (round === this.round) this.phase = 'idle'
      }
    },

    settle(result: DrillTry) {
      this.last = result
      if (this.firstTries[this.index] === null) this.firstTries[this.index] = result.correct
    },

    /** Transcribes a try at the current sentence and has it judged. */
    async attempt(audio: Spoken) {
      if (!this.pattern || !this.current) return
      const round = this.round
      this.error = ''
      this.phase = 'transcribing'
      try {
        const { text } = await transcribe(audio)
        if (round !== this.round) return
        if (!text) {
          this.error = t('common.noSpeech')
          return
        }
        await this.check(text)
      } catch (e) {
        if (round === this.round) this.error = (e as Error).message
      } finally {
        if (round === this.round) this.phase = 'idle'
      }
    },

    /** Has a try written at the current sentence judged. */
    async write(text: string) {
      const written = text.trim()
      if (!this.pattern || !this.current || !written) return
      const round = this.round
      this.error = ''
      try {
        await this.check(written)
      } catch (e) {
        if (round === this.round) this.error = (e as Error).message
      } finally {
        if (round === this.round) this.phase = 'idle'
      }
    },

    /** Has what was said or written for the current sentence judged; fails when that does. */
    async check(said: string) {
      if (!this.pattern || !this.current) return
      const round = this.round
      this.phase = 'checking'
      const verdict = await api<Omit<DrillTry, 'heard'>>(`/patterns/${this.pattern.id}/check`, {
        method: 'POST',
        json: { ...this.current, said, mode: this.mode },
      })
      if (round === this.round) this.settle({ heard: said, ...verdict })
    },

    /** Shows the answer without a try, which counts as not knowing it. */
    reveal() {
      if (this.current) this.settle({ heard: '', correct: false, improved: this.current.answer, explanation: null })
    },

    /** Goes to the next sentence; after the last one the round is recorded. */
    async next() {
      this.last = null
      this.error = ''
      if (this.index + 1 < this.items.length) {
        this.index++
        return
      }
      this.phase = 'done'
      if (!this.pattern) return
      try {
        const saved = await api<PatternStatus>(`/patterns/${this.pattern.id}/results`, {
          method: 'POST',
          json: { correct: this.score, total: this.items.length, mode: this.mode },
        })
        usePatternsStore().update(saved)
      } catch (e) {
        this.error = t('drill.notSaved', { error: (e as Error).message })
      }
    },
  },
})
