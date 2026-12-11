import { defineStore } from 'pinia'
import { api } from '../api'
import { t } from '../i18n'
import type { Level, Topic } from '../types'
import { LEVELS, useSettingsStore } from './settings'

/** What the learner types to add a topic; an empty opening line is written by the tutor. */
export interface TopicDraft {
  title: string
  situation: string
  opener: string
}

/** The category the learner's own topics are shown under. */
export const OWN = 'Yours'
/** The category of the tasks of the speaking part of the language's exam, shown level by level. */
export const EXAM = 'Exam'

/** Whether what was pasted is a web link and nothing else. */
export const isLink = (pasted: string) => /^https?:\/\/\S+$/.test(pasted.trim())

/** How long the learner speaks in a part of the exam: whole minutes in minutes, else seconds. */
export const duration = (seconds: number) =>
  seconds % 60 === 0 ? t('exam.minutes', { n: seconds / 60 }) : t('exam.seconds', { n: seconds })

const categoryOf = (topic: Topic) => (topic.custom ? OWN : (topic.category ?? 'Other'))

/** The topics to practise: the built-in ones, then the learner's own. */
export const useTopicsStore = defineStore('topics', {
  state: () => ({
    topics: [] as Topic[],
    loading: true,
    error: '',
    adding: false,
    addError: '',
    // The category chosen on the home page; kept while the app is open.
    category: '',
    // The level the tasks of the exam are shown at; the learner's level while none was chosen.
    level: '' as Level | '',
  }),
  getters: {
    /** The categories that have topics, in the order the backend lists them; the learner's own last. */
    categories: (state): string[] => [...new Set(state.topics.map(categoryOf))],
    /** The category whose topics are shown: the chosen one, or the first while none is or it is gone. */
    active(state): string {
      return this.categories.includes(state.category) ? state.category : (this.categories[0] ?? '')
    },
    /** The levels the exam has tasks at, from A1 up. */
    examLevels: (state): Level[] => LEVELS.filter((level) => state.topics.some((topic) => topic.levels.includes(level))),
    /** The level the tasks of the exam are shown at: the chosen one, else the learner's, else the first. */
    activeLevel(state): Level | '' {
      const learner = useSettingsStore().level
      for (const level of [state.level, learner]) if (level && this.examLevels.includes(level)) return level
      return this.examLevels[0] ?? ''
    },
    shown(state): Topic[] {
      const listed = state.topics.filter((topic) => categoryOf(topic) === this.active)
      if (this.active !== EXAM) return listed
      return listed.filter((topic) => this.activeLevel && topic.levels.includes(this.activeLevel))
    },
  },
  actions: {
    async load() {
      this.loading = true
      this.error = ''
      try {
        this.topics = await api<Topic[]>('/topics')
      } catch (e) {
        this.error = (e as Error).message
      } finally {
        this.loading = false
      }
    },

    /** Resolves with whether the topic was added; `addError` says why not. */
    async add(draft: TopicDraft): Promise<boolean> {
      this.adding = true
      this.addError = ''
      try {
        const json = { title: draft.title, situation: draft.situation, opener: draft.opener.trim() || null }
        this.topics.push(await api<Topic>('/topics', { method: 'POST', json }))
        this.category = OWN
        return true
      } catch (e) {
        this.addError = (e as Error).message
        return false
      } finally {
        this.adding = false
      }
    },

    /** Has a topic made from a text such as a news article, or from the page a link leads to; resolves with whether it was added. */
    async addFromText(text: string): Promise<boolean> {
      this.adding = true
      this.addError = ''
      try {
        const pasted = text.trim()
        const json = isLink(pasted) ? { url: pasted } : { text: pasted }
        this.topics.push(await api<Topic>('/topics/from-text', { method: 'POST', json }))
        this.category = OWN
        return true
      } catch (e) {
        this.addError = (e as Error).message
        return false
      } finally {
        this.adding = false
      }
    },

    async remove(id: number) {
      this.error = ''
      try {
        await api(`/topics/${id}`, { method: 'DELETE' })
        this.topics = this.topics.filter((t) => t.id !== id)
      } catch (e) {
        this.error = (e as Error).message
      }
    },
  },
})
