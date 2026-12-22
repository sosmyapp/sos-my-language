import { defineStore } from 'pinia'
import { api } from '../api'
import { fromSaved } from '../history'
import { t } from '../i18n'
import { transcribe, type Spoken, type Transcript } from '../transcribe'
import type { Card, Correction, Delivery, Level, Message, Mode, Phase, Review, SavedConversation, Topic } from '../types'

/** The conversation in progress with the tutor. */
export const usePracticeStore = defineStore('practice', {
  state: () => ({
    topic: null as Topic | null,
    // The level the conversation is held at, for a task of the exam; null for the learner's own.
    level: null as Level | null,
    // Whether the learner speaks or writes in it; one conversation is all the one or all the other.
    mode: 'speaking' as Mode,
    // What the exam shows the learner for the task, next to the conversation; null for most topics.
    card: null as Card | null,
    messages: [] as Message[],
    phase: 'idle' as Phase,
    error: '',
    // Bumped by begin(), so a slow request of an abandoned conversation is ignored.
    session: 0,
    // The saved conversation these lines go into; it is started with the first thing said.
    conversationId: null as number | null,
    // The learner's last line has not reached the saved conversation yet.
    unsaved: false,
    // How the conversation went, once the learner has wrapped it up.
    review: null as Review | null,
  }),
  getters: {
    /** The learner has said something, or the conversation is saved: the mode can no longer change. */
    underWay: (state) => state.messages.length > 1 || state.conversationId !== null,
    /** The learner spoke last: the tutor's reply is missing (it failed) or on its way. */
    awaitingReply: (state) => state.messages[state.messages.length - 1]?.role === 'learner',
    /** Something was said and answered, and it has not been reviewed yet. */
    canWrapUp(state): boolean {
      return state.conversationId !== null && !this.awaitingReply && !state.review
    },
  },
  actions: {
    begin(topic: Topic, level: Level | null = null, mode: Mode = 'speaking') {
      this.session++
      this.topic = topic
      this.level = level
      this.mode = mode
      // A task of the exam opens with its line at the level, as the backend saves it.
      const task = level ? topic.tasks?.[level] : undefined
      this.messages = [{ role: 'tutor', text: task?.opener || topic.opener }]
      this.card = task?.card ?? null
      if (this.card?.kind === 'scene') this.showScene(this.card)
      this.phase = 'idle'
      this.error = ''
      this.conversationId = null
      this.unsaved = false
      this.review = null
    },

    /** Goes on with a saved conversation where it was left, as it was held. Its topic is null when
     * that has been removed; the conversation knows what it is about by itself. */
    resume(saved: SavedConversation, topic: Topic | null) {
      const { title, situation, background } = saved
      const removed = { id: 0, opener: '', custom: true, category: null, levels: [], tasks: {} }
      this.begin(topic ?? { ...removed, title, situation, background }, saved.level, saved.mode)
      this.messages = saved.messages.map(fromSaved)
      this.conversationId = saved.id
      this.review = saved.review
    },

    /** Shows what the picture of a card shows in the learner's own language, once the backend has
     * written it; as it is until then, or if that fails. */
    async showScene(card: Card) {
      const session = this.session
      try {
        const { lines } = await api<{ lines: string[] }>('/topics/scene', { method: 'POST', json: { lines: card.lines } })
        if (session === this.session && this.card === card) this.card = { ...card, lines }
      } catch {
        // The scene stays as the exam's papers describe it.
      }
    },

    /** Transcribes what the learner said and gets the tutor's reply; resolves with the reply to read aloud. */
    async say(audio: Spoken): Promise<string | null> {
      const session = this.session
      this.error = ''
      this.phase = 'transcribing'
      let heard: Transcript
      try {
        heard = await transcribe(audio)
      } catch (e) {
        if (session === this.session) {
          this.error = (e as Error).message
          this.phase = 'idle'
        }
        return null
      }
      if (session !== this.session) return null
      if (!heard.text) {
        this.error = t('common.noSpeech')
        this.phase = 'idle'
        return null
      }
      return this.add(
        heard.text,
        heard.clarity === null
          ? null
          : { clarity: heard.clarity, unclearWords: heard.unclear_words, wordsPerMinute: heard.words_per_minute },
      )
    },

    /** Sends what the learner wrote; resolves with the tutor's reply. */
    async write(text: string): Promise<string | null> {
      // One line of the conversation, as each is told to the tutor.
      const line = text.trim().replace(/\s+/g, ' ')
      if (!line || this.awaitingReply) return null
      return this.add(line, null)
    },

    /** Adds the learner's line to the conversation and gets the tutor's reply to it. */
    async add(text: string, delivery: Delivery | null): Promise<string | null> {
      this.messages.push({ role: 'learner', text, correction: null, delivery })
      this.unsaved = true
      // A review covers the conversation as it was; the backend drops it too.
      this.review = null
      return this.requestReply()
    },

    /** Gets the tutor's reply to the learner's last line; also used to ask again after a failure. */
    async requestReply(): Promise<string | null> {
      if (!this.topic || !this.awaitingReply) return null
      const session = this.session
      this.error = ''
      this.phase = 'thinking'
      try {
        if (this.conversationId === null) {
          const json = { topic_id: this.topic.id, mode: this.mode, ...(this.level ? { level: this.level } : {}) }
          const started = await api<{ id: number }>('/conversations', { method: 'POST', json })
          if (session !== this.session) return null
          this.conversationId = started.id
        }
        const saved = `/conversations/${this.conversationId}`
        if (this.unsaved) {
          const { text, delivery } = this.messages[this.messages.length - 1]
          const spoken = delivery && {
            clarity: delivery.clarity,
            unclear_words: delivery.unclearWords,
            words_per_minute: delivery.wordsPerMinute,
          }
          await api(`${saved}/messages`, { method: 'POST', json: { text, delivery: spoken ?? null } })
          if (session !== this.session) return null
          this.unsaved = false
        }
        const data = await api<{ reply: string; correction: Correction | null }>(`${saved}/reply`, { method: 'POST' })
        if (session !== this.session) return null
        this.messages[this.messages.length - 1].correction = data.correction
        this.messages.push({ role: 'tutor', text: data.reply })
        this.phase = 'idle'
        return data.reply
      } catch (e) {
        if (session === this.session) {
          this.error = t('practice.replyFailed', { error: (e as Error).message })
          this.phase = 'idle'
        }
        return null
      }
    },

    /** Ends the conversation with a review of it, which is saved with the conversation. */
    async wrapUp() {
      if (!this.canWrapUp) return
      const session = this.session
      this.error = ''
      this.phase = 'reviewing'
      try {
        const review = await api<Review>(`/conversations/${this.conversationId}/review`, { method: 'POST' })
        if (session !== this.session) return
        this.review = review
      } catch (e) {
        if (session === this.session) this.error = t('practice.summaryFailed', { error: (e as Error).message })
      } finally {
        if (session === this.session) this.phase = 'idle'
      }
    },
  },
})
