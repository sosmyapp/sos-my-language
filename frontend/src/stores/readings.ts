import { defineStore } from 'pinia'
import { api } from '../api'
import type { Level, Reading, ReadingSummary, ReadingTranslation } from '../types'

/** Texts to read, written at the learner's level and kept to read again. */
export const useReadingsStore = defineStore('readings', {
  state: () => ({
    readings: [] as ReadingSummary[],
    loading: true,
    error: '',
    // Topics suggested for the level chosen last.
    suggestions: [] as string[],
    // Where they come from: what the exam's reading texts are about, or any area at all.
    scope: 'exam' as 'exam' | 'any',
    // Every topic suggested while the app is open, so the next ones are others (the newest 40).
    shown: [] as string[],
    suggesting: false,
    suggestError: '',
    writing: false,
    writeError: '',
    // The reading open, and why it could not be opened.
    current: null as Reading | null,
    opening: false,
    openError: '',
    // Whether the sentences are shown with their translation; kept while the app is open.
    showTranslation: false,
    // The translations of the sentences of one reading, by sentence id, as on a video's page.
    translations: {} as Record<number, string>,
    // What its words to learn mean in it, by word; written with the translation.
    meanings: {} as Record<string, string>,
    translatedFor: null as number | null,
    // How many of its sentences are still without a translation; asking again tries them again.
    untranslated: 0,
    translating: false,
    translateError: '',
  }),
  actions: {
    async load() {
      this.loading = true
      this.error = ''
      try {
        this.readings = await api<ReadingSummary[]>('/readings')
      } catch (e) {
        this.error = (e as Error).message
      } finally {
        this.loading = false
      }
    },

    /** Topics to read about at a level, other than those suggested before. */
    async topicsFor(level: Level, scope: 'exam' | 'any'): Promise<string[]> {
      const { topics } = await api<{ topics: string[] }>('/readings/suggestions', {
        method: 'POST',
        json: { level, scope, shown: this.shown },
      })
      this.shown = [...this.shown, ...topics].slice(-40)
      return topics
    },

    /** Has topics suggested to read about at a level, from the areas chosen. */
    async suggest(level: Level) {
      this.suggesting = true
      this.suggestError = ''
      try {
        this.suggestions = await this.topicsFor(level, this.scope)
      } catch (e) {
        this.suggestError = (e as Error).message
      } finally {
        this.suggesting = false
      }
    },

    /** Has a text written at a level on a topic from any area of life, taken at random. */
    async writeAnything(level: Level): Promise<Reading | null> {
      this.writing = true
      this.writeError = ''
      let topics: string[]
      try {
        topics = await this.topicsFor(level, 'any')
      } catch (e) {
        this.writeError = (e as Error).message
        this.writing = false
        return null
      }
      if (!topics.length) {
        this.writing = false
        return null
      }
      return this.write(topics[Math.floor(Math.random() * topics.length)], level)
    },

    /** Has a text written on a topic at a level; resolves with it, or null with `writeError` set. */
    async write(topic: string, level: Level): Promise<Reading | null> {
      this.writing = true
      this.writeError = ''
      try {
        const reading = await api<Reading>('/readings', { method: 'POST', json: { topic: topic.trim(), level } })
        const { paragraphs: _paragraphs, words: _words, ...summary } = reading
        this.readings.unshift(summary)
        this.current = reading
        return reading
      } catch (e) {
        this.writeError = (e as Error).message
        return null
      } finally {
        this.writing = false
      }
    },

    async open(id: number) {
      if (this.current?.id === id) return
      this.opening = true
      this.openError = ''
      this.current = null
      try {
        this.current = await api<Reading>(`/readings/${id}`)
      } catch (e) {
        this.openError = (e as Error).message
      } finally {
        this.opening = false
      }
    },

    /** Has a reading's sentences translated into the learner's language; they are kept by the
     * backend, so this is quick after the first time. */
    async translate(id: number) {
      if (this.translatedFor !== id) {
        this.translations = {}
        this.meanings = {}
      }
      this.translatedFor = id
      this.untranslated = 0
      this.translateError = ''
      this.translating = true
      try {
        const found = await api<ReadingTranslation>(`/readings/${id}/translations`, { method: 'POST' })
        if (this.translatedFor === id) {
          this.translations = Object.fromEntries(found.lines.map((l) => [l.line, l.text]))
          this.meanings = Object.fromEntries((found.words ?? []).map((w) => [w.word, w.meaning]))
          this.untranslated = found.missing
        }
      } catch (e) {
        if (this.translatedFor === id) this.translateError = (e as Error).message
      } finally {
        if (this.translatedFor === id) this.translating = false
      }
    },

    /** Deletes a reading; resolves with whether it was deleted, with `error` set when not. */
    async remove(id: number): Promise<boolean> {
      this.error = ''
      try {
        await api(`/readings/${id}`, { method: 'DELETE' })
        this.readings = this.readings.filter((r) => r.id !== id)
        if (this.current?.id === id) this.current = null
        return true
      } catch (e) {
        this.error = (e as Error).message
        return false
      }
    },
  },
})
