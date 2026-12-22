import { defineStore } from 'pinia'
import { api } from '../api'
import type { Level, Writing, WritingLevel, WritingSummary, WritingUnit } from '../types'

// Drafts are saved one after another, so that an older one never replaces a newer one.
let saves: Promise<unknown> = Promise.resolve()

/** Tasks like those of the writing part of an exam, ideas for free writing, the texts written for them, and the feedback. */
export const useWritingsStore = defineStore('writings', {
  state: () => ({
    // The tasks there are at each level, in the language being learned.
    levels: [] as WritingLevel[],
    unit: 'words' as WritingUnit,
    writings: [] as WritingSummary[],
    loading: true,
    error: '',
    // Whether the form offers the tasks of the exam or free writing.
    scope: 'exam' as 'exam' | 'free',
    // Topics suggested for free writing.
    suggestions: [] as string[],
    // Every topic suggested while the app is open, so the next ones are others (the newest 40).
    shown: [] as string[],
    suggesting: false,
    suggestError: '',
    making: false,
    makeError: '',
    // The task open, and why it could not be opened.
    current: null as Writing | null,
    opening: false,
    openError: '',
    saveError: '',
    // The text being read by the model, by the id of its task.
    checking: null as number | null,
    checkError: '',
  }),
  actions: {
    async load() {
      this.loading = true
      this.error = ''
      try {
        const [tasks, writings] = await Promise.all([
          api<{ unit: WritingUnit; levels: WritingLevel[] }>('/writing-tasks'),
          api<WritingSummary[]>('/writings'),
        ])
        this.unit = tasks.unit
        this.levels = tasks.levels
        this.writings = writings
      } catch (e) {
        this.error = (e as Error).message
      } finally {
        this.loading = false
      }
    },

    /** Has a task made; `task` is its place among those of the level, or among the
     * kinds of free writing. Resolves with it, or null
     * with `makeError` set. */
    async make(level: Level, task: number, topic: string): Promise<Writing | null> {
      this.making = true
      this.makeError = ''
      try {
        const writing = await api<Writing>('/writings', {
          method: 'POST',
          json: { level, task, free: this.scope === 'free', topic: topic.trim() },
        })
        this.current = writing
        this.openError = this.saveError = this.checkError = ''
        return writing
      } catch (e) {
        this.makeError = (e as Error).message
        return null
      } finally {
        this.making = false
      }
    },

    /** Has topics suggested for a kind of free writing, by its place among them. */
    async suggest(level: Level, task: number) {
      this.suggesting = true
      this.suggestError = ''
      try {
        const { topics } = await api<{ topics: string[] }>('/writings/suggestions', {
          method: 'POST',
          json: { level, task, shown: this.shown },
        })
        this.suggestions = topics
        this.shown = [...this.shown, ...topics].slice(-40)
      } catch (e) {
        this.suggestError = (e as Error).message
      } finally {
        this.suggesting = false
      }
    },

    /** Topics for one kind of text do not suit another. */
    forgetSuggestions() {
      this.suggestions = []
      this.suggestError = ''
    },

    async open(id: number) {
      this.saveError = ''
      if (this.checking !== id) this.checkError = ''
      if (this.current?.id === id) return
      this.opening = true
      this.openError = ''
      this.current = null
      try {
        const writing = await api<Writing>(`/writings/${id}`)
        this.current = writing
      } catch (e) {
        this.openError = (e as Error).message
      } finally {
        this.opening = false
      }
    },

    /** Keeps what was written so far; resolves with whether it was saved. */
    async save(id: number, text: string): Promise<boolean> {
      // At once, so that the page shows it when it is opened again before it is saved.
      if (this.current?.id === id) this.current.text = text
      const save = saves.then(() => api(`/writings/${id}`, { method: 'PUT', json: { text } }))
      saves = save.catch(() => {})
      try {
        await save
        this.saveError = ''
        return true
      } catch (e) {
        this.saveError = (e as Error).message
        return false
      }
    },

    /** Hands the text in and gets the feedback on it. */
    async handIn(id: number, text: string) {
      if (this.checking !== null || !text.trim()) return
      this.checking = id
      this.checkError = ''
      if (this.current?.id === id) this.current.text = text
      try {
        await saves
        const writing = await api<Writing>(`/writings/${id}/feedback`, { method: 'POST', json: { text } })
        if (this.current?.id === id) this.current = writing
        const listed = this.writings.find((w) => w.id === id)
        if (listed) listed.done = true
      } catch (e) {
        this.checkError = (e as Error).message
      } finally {
        this.checking = null
      }
    },

    async remove(id: number) {
      this.error = ''
      try {
        await api(`/writings/${id}`, { method: 'DELETE' })
        this.writings = this.writings.filter((w) => w.id !== id)
        if (this.current?.id === id) this.current = null
      } catch (e) {
        this.error = (e as Error).message
      }
    },
  },
})
