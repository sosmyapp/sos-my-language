<script setup lang="ts">
import LookupText from '../components/LookupText.vue'
import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import { api } from '../api'
import { LEVELS, useSettingsStore } from '../stores/settings'
import CorrectionCard from '../components/CorrectionCard.vue'
import DeliveryNote from '../components/DeliveryNote.vue'
import ModeSwitch from '../components/ModeSwitch.vue'
import MorseSignal from '../components/MorseSignal.vue'
import ReviewCard from '../components/ReviewCard.vue'
import WritingField from '../components/WritingField.vue'
import { micProblem, useRecorder } from '../composables/useRecorder'
import { useSpeech } from '../composables/useSpeech'
import { percent, useModelsStore } from '../stores/models'
import { usePracticeStore } from '../stores/practice'
import { duration } from '../stores/topics'
import type { SavedConversation, Topic } from '../types'
import { t, tc } from '../i18n'

// A new conversation on a topic, by the topic's id, or a saved one to go on with, by its own.
const props = defineProps<{ id?: number; conversation?: number }>()

const CARD_HEADINGS = { scene: 'exam.scene', data: 'exam.data', text: 'exam.text', points: 'exam.points' } as const

const store = usePracticeStore()
const settings = useSettingsStore()
const speech = useSpeech()
const recorder = useRecorder()

const loading = ref(true)
const error = ref('') // Problems of this page: loading the topic, the microphone.
// The tutor's newest line is heard first; its text is shown only on request.
const showLatest = ref(false)
const bottom = ref<HTMLElement | null>(null)
const text = ref('') // What the learner is writing.
const field = ref<InstanceType<typeof WritingField> | null>(null)

const busy = computed(() => store.phase !== 'idle')
// Set while the speech recognition model is still downloading, which the first recording waits for.
const models = useModelsStore()
const recognitionDownload = computed(() => {
  const model = models.byId('speech-to-text')
  return model?.state === 'downloading' ? model : null
})
watch(
  () => store.phase,
  (now) => {
    if (now === 'transcribing') void models.check()
  },
)
// What the store holds is what this page is for, not what an earlier page left there.
const ready = computed(() =>
  props.conversation === undefined ? store.topic?.id === props.id : store.conversationId === props.conversation,
)
const latestTutor = computed(() => store.messages.map((m) => m.role).lastIndexOf('tutor'))

// In writing the line is there to read; it is read aloud only on request.
function hear(text: string | null) {
  if (!text || store.mode === 'writing') return
  showLatest.value = false
  speech.speak(text)
}

// The level a task of the exam was chosen at on the home page; the conversation is held at it.
const route = useRoute()
const level = computed(() => LEVELS.find((l) => l === route.query.level) ?? null)
// The task of the exam at that level, when the topic is one.
const task = computed(() => (store.level ? store.topic?.tasks?.[store.level] : undefined))

function begin(topic: Topic) {
  recorder.release()
  speech.stop()
  store.begin(topic, level.value, settings.mode)
  error.value = ''
  text.value = ''
  hear(store.messages[0].text)
}

/** Goes on with a saved conversation where it was left. */
async function resume(id: number) {
  const saved = await api<SavedConversation>(`/conversations/${id}`)
  // It goes on in the language it was held in.
  await settings.practise(saved.language)
  const topic = saved.topic_id === null ? null : (await api<Topic[]>('/topics')).find((t) => t.id === saved.topic_id)
  recorder.release()
  speech.stop()
  store.resume(saved, topic ?? null)
  if (!store.awaitingReply) hear(store.messages[latestTutor.value].text)
}

async function startSpeaking() {
  error.value = ''
  store.error = ''
  speech.stop()
  try {
    await recorder.start()
  } catch (e) {
    error.value = micProblem(e)
  }
}

async function stopSpeaking() {
  const audio = await recorder.stop()
  if (!audio) {
    error.value = t('common.nothingRecorded')
    return
  }
  hear(await store.say(audio))
}

async function send() {
  if (busy.value || store.awaitingReply || !text.value.trim()) return
  error.value = ''
  speech.stop()
  const sent = store.write(text.value)
  text.value = ''
  await sent
}

function wrapUp() {
  speech.stop()
  void store.wrapUp()
}

async function retryReply() {
  hear(await store.requestReply())
}

async function load() {
  loading.value = true
  error.value = ''
  try {
    if (props.conversation !== undefined) await resume(props.conversation)
    else {
      const topic = (await api<Topic[]>('/topics')).find((t) => t.id === props.id)
      if (topic) begin(topic)
      else error.value = t('practice.notFound')
    }
  } catch (e) {
    error.value = (e as Error).message
  } finally {
    loading.value = false
  }
  // A saved conversation is shown from its end, where it goes on.
  await nextTick()
  if (store.underWay) bottom.value?.scrollIntoView?.({ block: 'end' })
}

watch(
  () => [store.messages.length, store.review],
  async () => {
    await nextTick()
    bottom.value?.scrollIntoView?.({ behavior: 'smooth', block: 'end' })
  },
)
// Ready to be written in as soon as the page or the mode shows the field.
watch(field, (shown) => shown?.focus())
// The switch works until the learner has said something.
watch(
  () => settings.mode,
  (mode) => {
    if (store.underWay || !store.messages.length) return
    speech.stop()
    store.mode = mode
    hear(store.messages[0].text)
  },
)
watch(() => [props.id, props.conversation], load)
onMounted(load)
onBeforeUnmount(() => {
  speech.stop()
  recorder.release()
})
</script>

<template>
  <main class="mx-auto max-w-3xl p-4 sm:p-6">
    <div class="flex flex-wrap items-center justify-between gap-2">
      <RouterLink v-if="conversation !== undefined" class="link text-sm" :to="{ name: 'history' }">{{ t('history.back') }}</RouterLink>
      <RouterLink v-else class="link text-sm" :to="{ name: 'home' }">{{ t('practice.allTopics') }}</RouterLink>
      <ModeSwitch :mode="store.mode" :disabled="store.underWay || busy || recorder.recording.value" />
    </div>

    <div v-if="loading" class="flex justify-center py-16">
      <MorseSignal animated />
    </div>

    <template v-else-if="ready && store.topic">
      <header class="mt-2 flex flex-wrap items-end justify-between gap-2">
        <div>
          <h1 class="text-2xl font-semibold">
            {{ tc(store.topic.title) }}
            <span v-if="store.level" class="badge badge-primary badge-soft badge-sm align-middle">{{ store.level }}</span>
          </h1>
          <p v-if="task" class="text-xs font-medium text-secondary">
            {{ task.exam }} · {{ task.part }}<template v-if="task.seconds"> · {{ duration(task.seconds) }}</template>
          </p>
          <p class="text-sm text-base-content/70">{{ tc(store.topic.situation) }}</p>
        </div>
        <button
          v-if="conversation === undefined"
          class="btn btn-ghost btn-sm"
          :disabled="busy || recorder.recording.value"
          @click="begin(store.topic)"
        >
          {{ t('practice.startOver') }}
        </button>
      </header>

      <!-- What the exam shows the learner for the task, as its papers print it. -->
      <section v-if="store.card" class="card card-border mt-3 bg-base-100" :aria-label="t(CARD_HEADINGS[store.card.kind])">
        <div class="card-body gap-2 p-4">
          <h2 class="text-xs font-semibold tracking-wide text-base-content/60 uppercase">{{ t(CARD_HEADINGS[store.card.kind]) }}</h2>
          <ul v-if="store.card.kind === 'scene'" class="list-disc space-y-1 pl-5">
            <li v-for="(line, i) in store.card.lines" :key="i">{{ line }}</li>
          </ul>
          <template v-else-if="store.card.kind === 'points'">
            <p class="font-medium">{{ store.card.lines[0] }}</p>
            <ul class="list-disc space-y-1 pl-5">
              <li v-for="(line, i) in store.card.lines.slice(1)" :key="i">{{ line }}</li>
            </ul>
          </template>
          <template v-else-if="store.card.kind === 'data'">
            <p class="font-medium">{{ store.card.lines[0] }}</p>
            <table class="table table-sm w-auto">
              <tbody>
                <tr v-for="(row, i) in store.card.lines.slice(1)" :key="i">
                  <td>{{ row.split(' | ')[0] }}</td>
                  <td class="font-semibold">{{ row.split(' | ')[1] }}</td>
                </tr>
              </tbody>
            </table>
          </template>
          <template v-else>
            <p v-for="(line, i) in store.card.lines" :key="i" class="leading-relaxed">{{ line }}</p>
          </template>
        </div>
      </section>

      <details v-if="store.topic.background" class="collapse-arrow collapse mt-3 border border-base-300 bg-base-100">
        <summary class="collapse-title text-sm font-medium">{{ t('practice.background') }}</summary>
        <p class="collapse-content text-sm text-base-content/80">{{ store.topic.background }}</p>
      </details>

      <section class="mt-4 flex flex-col gap-1" :aria-label="t('practice.conversation')">
        <template v-for="(message, i) in store.messages" :key="i">
          <div class="chat" :class="message.role === 'tutor' ? 'chat-start' : 'chat-end'">
            <div class="chat-header text-xs text-base-content/60">{{ message.role === 'tutor' ? t('common.partner') : t('common.you') }}</div>
            <div class="chat-bubble" :class="message.role === 'learner' ? 'chat-bubble-primary' : ''">
              <template v-if="i === latestTutor && !showLatest && store.mode === 'speaking'">
                <span class="italic opacity-70">{{ speech.speaking.value ? t('practice.speaking') : t('practice.listenFirst') }}</span>
              </template>
              <LookupText v-else-if="message.role === 'tutor'" :text="message.text" /><template v-else>{{ message.text }}</template>
            </div>
            <div v-if="i === latestTutor" class="chat-footer mt-1 flex gap-1">
              <button class="btn btn-xs" @click="speech.speak(message.text)">{{ t(store.mode === 'writing' ? 'common.hearIt' : 'practice.replay') }}</button>
              <button v-if="!showLatest && store.mode === 'speaking'" class="btn btn-xs" @click="showLatest = true">{{ t('practice.showText') }}</button>
            </div>
            <DeliveryNote v-else-if="message.delivery" :delivery="message.delivery" />
          </div>

          <CorrectionCard v-if="message.correction" :correction="message.correction" @hear="speech.speak" />
        </template>

        <div v-if="busy" class="flex items-center gap-2 py-2 text-sm text-base-content/60">
          <MorseSignal animated />
          <template v-if="store.phase === 'transcribing' && recognitionDownload">
            {{
              t('practice.downloadingRecognition', {
                percent: percent(recognitionDownload) === null ? '' : ` — ${percent(recognitionDownload)}%`,
              })
            }}
          </template>
          <template v-else-if="store.phase === 'reviewing'">{{ t('practice.writingSummary') }}</template>
          <template v-else>
            {{ store.phase === 'transcribing' ? t('common.listening') : t('practice.thinking') }}
          </template>
        </div>

        <template v-if="store.review">
          <ReviewCard class="mt-3" :review="store.review" :messages="store.messages" @hear="speech.speak" />
          <p class="mt-1 text-sm text-base-content/60">
            {{ t('practice.savedBefore') }}<RouterLink class="link" :to="{ name: 'history' }">{{ t('nav.history') }}</RouterLink
            >{{ t('practice.savedAfter') }}
          </p>
        </template>
        <!-- Scrolled to with room for the bar that stays at the bottom of the window, which would cover it. -->
        <div ref="bottom" class="scroll-mb-48"></div>
      </section>

      <div v-if="error || store.error" role="alert" class="alert alert-error alert-soft mt-4">
        {{ error || store.error }}
      </div>

      <div class="sticky bottom-0 mt-4 flex flex-wrap items-center justify-center gap-2 bg-base-200 py-4">
        <form v-if="store.mode === 'writing'" class="flex w-full flex-wrap items-end justify-end gap-2" @submit.prevent="send">
          <WritingField
            ref="field"
            v-model="text"
            class="basis-full"
            :label="t('practice.writeMessage', { language: settings.learningName })"
            :maxlength="2000"
            @enter="send"
          />
          <button v-if="store.awaitingReply && !busy" type="button" class="btn" @click="retryReply">{{ t('practice.askAgain') }}</button>
          <button v-if="store.canWrapUp" type="button" class="btn" :disabled="busy" @click="wrapUp">{{ t('practice.wrapUp') }}</button>
          <button class="btn btn-primary" :disabled="busy || store.awaitingReply || !text.trim()">{{ t('practice.send') }}</button>
        </form>
        <button v-else-if="recorder.recording.value" class="btn btn-error btn-lg" @click="stopSpeaking">
          <span class="inline-block size-3 animate-pulse rounded-full bg-current"></span>
          {{ t('common.stop') }}
        </button>
        <template v-else>
          <button class="btn btn-primary btn-lg" :disabled="busy" @click="startSpeaking">{{ t('practice.startSpeaking') }}</button>
          <button v-if="store.awaitingReply && !busy" class="btn btn-lg" @click="retryReply">{{ t('practice.askAgain') }}</button>
          <button v-if="store.canWrapUp" class="btn btn-lg" :disabled="busy" @click="wrapUp">{{ t('practice.wrapUp') }}</button>
        </template>
      </div>
    </template>

    <div v-else role="alert" class="alert alert-error mt-4">{{ error || t('practice.cannotOpen') }}</div>
  </main>
</template>
