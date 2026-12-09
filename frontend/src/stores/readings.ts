import { defineStore } from 'pinia'
import { api } from '../api'
import type { Level, Reading, ReadingSummary } from '../types'

/** Texts to read, written at the learner's level and kept to read again. */
export const useReadingsStore = defineStore('readings', {
  state: () => ({
    readings: [] as ReadingSummary[],
    loading: true,
    error: '',
    // Topics suggested for the level chosen last.
    suggestions: [] as string[],
    suggesting: false,
    suggestError: '',
    writing: false,
    writeError: '',
    // The reading open, and why it could not be opened.
    current: null as Reading | null,
    opening: false,
    openError: '',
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

    /** Has topics suggested to read about at a level. */
    async suggest(level: Level) {
      this.suggesting = true
      this.suggestError = ''
      try {
        this.suggestions = (await api<{ topics: string[] }>('/readings/suggestions', { method: 'POST', json: { level } })).topics
      } catch (e) {
        this.suggestError = (e as Error).message
      } finally {
        this.suggesting = false
      }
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
