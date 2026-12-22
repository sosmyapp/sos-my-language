<script setup lang="ts">
import LookupText from '../components/LookupText.vue'
import { computed, nextTick, onBeforeUnmount, onMounted, reactive, ref, watch } from 'vue'
import MarkedWords from '../components/MarkedWords.vue'
import ModeSwitch from '../components/ModeSwitch.vue'
import MorseSignal from '../components/MorseSignal.vue'
import WritingField from '../components/WritingField.vue'
import { micProblem, useRecorder } from '../composables/useRecorder'
import { useSpeech } from '../composables/useSpeech'
import { source, useCorrectionsStore, withoutAnswer } from '../stores/corrections'
import { useSettingsStore } from '../stores/settings'
import { t, tc } from '../i18n'
import type { SavedCorrection } from '../types'

// Every correction from the saved conversations, pattern practice, and shadowing, to practise by saying the better sentence aloud or by
// writing it; a sentence of a video is written as it is heard.
const store = useCorrectionsStore()
const settings = useSettingsStore()
const speech = useSpeech()
const recorder = useRecorder()

const error = ref('') // Problems of this page: the microphone.
// The correction being recorded.
const speaking = ref<string | null>(null)
// The correction whose "Remove" was pressed once; removing takes a second press.
const confirming = ref<string | null>(null)
const showPracticed = ref(false)

// In writing the better sentence is hidden, or it would only be copied: it is shown once it was
// written right, or on request, and hidden again to write it from memory.
const isWriting = computed(() => store.mode === 'writing')
const writing = ref<string | null>(null) // The correction being written.
const text = ref('')
const revealed = reactive(new Set<string>())
// Those whose explanation was asked for: it often names the answer, so it is a hint, not shown at once.
const hinted = reactive(new Set<string>())
const field = ref<InstanceType<typeof WritingField>[] | null>(null)
const hidden = (c: SavedCorrection) =>
  isWriting.value && !revealed.has(c.id) && (writing.value === c.id || !store.results[c.id]?.matched)

async function startWriting(id: string) {
  writing.value = id
  text.value = ''
  // Once the answer was seen, it is written from memory: without the hint too.
  if (revealed.delete(id) || store.results[id]?.matched) hinted.delete(id)
  delete store.results[id]
  const item = store.items.find((c) => c.id === id)
  if (item?.kind === 'shadowing') speech.speak(item.improved)
  await nextTick()
  field.value?.[0]?.focus()
}

async function checkWriting(id: string) {
  if (busy.value) return
  store.error = ''
  await store.write(id, text.value)
  if (store.results[id]?.matched) writing.value = null
}

function reveal(id: string) {
  revealed.add(id)
  writing.value = null
}

// What was tried in one mode says nothing about the other.
watch(
  () => settings.mode,
  () => {
    writing.value = null
    revealed.clear()
    hinted.clear()
    store.results = {}
  },
)

// A correction said right during this visit stays where it is, so its result can be read.
const shown = computed(() => store.ofKind.filter((c) => showPracticed.value || store.times(c) === 0 || store.results[c.id]))
const practiced = computed(() => store.ofKind.length - store.remaining)
// Better expressions from conversations and patterns, apart from sentences of videos not said right after them.
const TABS = [
  { kind: 'expression', label: 'corrections.expressions', none: 'corrections.noExpressions', intro: 'corrections.introWriting' },
  { kind: 'shadowing', label: 'corrections.shadowing', none: 'corrections.noShadowing', intro: 'corrections.introDictation' },
] as const
// In writing, the sentences of videos are for dictation.
const labelOf = (tab: (typeof TABS)[number]) => (isWriting.value && tab.kind === 'shadowing' ? 'video.dictate' : tab.label)
const tab = computed(() => TABS.find((tab) => tab.kind === store.kind)!)
const busy = computed(() => speaking.value !== null || store.checking !== null)

async function remove(id: string) {
  await store.remove(id)
  confirming.value = null
}

async function start(id: string) {
  error.value = ''
  store.error = ''
  speech.stop()
  try {
    await recorder.start()
    speaking.value = id
  } catch (e) {
    error.value = micProblem(e)
  }
}

async function stop() {
  const id = speaking.value
  const audio = await recorder.stop()
  speaking.value = null
  if (id === null) return
  if (!audio) error.value = t('common.nothingRecorded')
  else await store.attempt(id, audio)
}

onMounted(() => {
  store.results = {}
  void store.load()
})
onBeforeUnmount(() => {
  speech.stop()
  recorder.release()
})
</script>

<template>
  <main class="mx-auto max-w-3xl p-4 sm:p-6">
    <div class="flex flex-wrap items-center justify-between gap-2">
      <h1 class="text-2xl font-semibold">{{ t('nav.corrections') }}</h1>
      <ModeSwitch :disabled="busy" />
    </div>
    <p class="text-sm text-base-content/70">
      {{ t(isWriting ? tab.intro : 'corrections.intro') }}
    </p>

    <div v-if="store.loading" class="flex justify-center py-16">
      <MorseSignal animated />
    </div>
    <template v-else>
      <div v-if="error || store.error" role="alert" class="alert alert-error alert-soft mt-4">{{ error || store.error }}</div>

      <div v-if="!store.items.length && !store.error" class="card card-border mt-4 bg-base-100">
        <div class="card-body items-start">
          <p>{{ t('corrections.none') }}</p>
          <RouterLink class="btn btn-primary btn-sm" :to="{ name: 'home' }">{{ t('common.pickTopic') }}</RouterLink>
        </div>
      </div>

      <div v-if="store.items.length" class="mt-4 flex flex-wrap gap-2" role="tablist" :aria-label="t('nav.corrections')">
        <button
          v-for="tab in TABS"
          :key="tab.kind"
          role="tab"
          :aria-selected="tab.kind === store.kind"
          class="btn btn-sm rounded-full"
          :class="tab.kind === store.kind ? 'btn-primary' : 'btn-ghost bg-base-100'"
          @click="store.kind = tab.kind"
        >
          {{ t(labelOf(tab)) }}
          <span v-if="store.left[tab.kind]" class="badge badge-sm">{{ store.left[tab.kind] }}</span>
        </button>
      </div>

      <p v-if="store.items.length && !store.ofKind.length" class="mt-4 text-base-content/70">
        {{ t(isWriting && tab.kind === 'shadowing' ? 'corrections.noDictation' : tab.none) }}
      </p>

      <div v-else-if="store.items.length" class="mt-4 flex flex-wrap items-center justify-between gap-2 text-sm">
        <span>{{ t(isWriting ? 'corrections.countsWritten' : 'corrections.counts', { remaining: store.remaining, practiced }) }}</span>
        <label v-if="practiced" class="label cursor-pointer gap-2">
          <input v-model="showPracticed" type="checkbox" class="toggle toggle-sm" />
          {{ t(isWriting ? 'corrections.showWritten' : 'corrections.showPracticed') }}
        </label>
      </div>

      <p v-if="store.ofKind.length && !shown.length" class="mt-4 text-base-content/70">
        {{ t(isWriting ? 'corrections.allWritten' : 'corrections.allDone') }}
      </p>

      <ul class="mt-3 grid gap-3">
        <li v-for="c in shown" :key="c.id" class="card card-border bg-base-100">
          <div class="card-body gap-2">
            <template v-if="c.kind === 'shadowing'">
              <!-- What was heard is not a wrong sentence, so it is not crossed out. -->
              <p v-if="!hidden(c)" class="text-lg font-medium"><LookupText :text="c.improved" /></p>
              <!-- One that was only written was not heard. -->
              <template v-if="!isWriting && c.original">
                <p class="text-sm">
                  <span class="text-base-content/60">{{ t('corrections.heard') }}</span> {{ c.original }}
                </p>
                <p class="text-sm text-base-content/70">{{ c.explanation }}</p>
              </template>
            </template>
            <template v-else>
              <p v-if="c.prompt" class="text-sm text-base-content/70">{{ c.prompt }}</p>
              <p class="text-base-content/60 line-through">{{ c.original }}</p>
              <p v-if="!hidden(c)" class="text-lg font-medium text-success"><LookupText :text="c.improved" /></p>
              <p v-if="!hidden(c) || hinted.has(c.id)" class="text-sm text-base-content/70">{{ hidden(c) ? withoutAnswer(c.explanation, c.improved) : c.explanation }}</p>
            </template>

            <WritingField
              v-if="writing === c.id"
              ref="field"
              v-model="text"
              :label="t('drill.writeIn', { language: settings.learningName })"
              :readonly="store.checking === c.id"
              @enter="checkWriting(c.id)"
            />

            <div class="flex flex-wrap items-center gap-2">
              <button v-if="!hidden(c) || c.kind === 'shadowing'" class="btn btn-sm" @click="speech.speak(c.improved)">{{ t('common.hearIt') }}</button>
              <template v-if="isWriting">
                <button v-if="writing === c.id" class="btn btn-primary btn-sm" :disabled="busy || !text.trim()" @click="checkWriting(c.id)">
                  {{ t('drill.check') }}
                </button>
                <button v-else class="btn btn-primary btn-sm" :disabled="busy" @click="startWriting(c.id)">
                  {{ t(c.kind === 'shadowing' ? 'video.dictate' : 'corrections.writeIt') }}
                </button>
                <button v-if="hidden(c) && c.kind === 'expression' && c.explanation && !hinted.has(c.id)" class="btn btn-ghost btn-sm" @click="hinted.add(c.id)">
                  {{ t('corrections.showHint') }}
                </button>
                <button v-if="hidden(c)" class="btn btn-ghost btn-sm" :disabled="busy" @click="reveal(c.id)">{{ t('drill.showAnswer') }}</button>
              </template>
              <button v-else-if="speaking === c.id" class="btn btn-error btn-sm" @click="stop">
                <span class="inline-block size-2 animate-pulse rounded-full bg-current"></span>
                {{ t('common.stop') }}
              </button>
              <button v-else class="btn btn-primary btn-sm" :disabled="busy" @click="start(c.id)">{{ t('corrections.sayIt') }}</button>
              <span v-if="store.checking === c.id" class="flex items-center gap-2 text-sm text-base-content/60">
                <MorseSignal animated /> {{ t(isWriting ? 'drill.checking' : 'common.listening') }}
              </span>
              <span v-if="store.times(c)" class="badge badge-success badge-soft">
                {{ t(isWriting ? 'corrections.writtenRight' : 'corrections.saidRight', { n: store.times(c) }) }}
              </span>
              <RouterLink v-if="source(c)" class="link ml-auto text-xs text-base-content/60" :to="source(c)!">
                {{ t('corrections.from', { title: tc(c.title) }) }}
              </RouterLink>
              <span v-else class="ml-auto text-xs text-base-content/60">{{ t('corrections.fromDeleted', { title: tc(c.title) }) }}</span>
              <template v-if="confirming === c.id">
                <button class="btn btn-error btn-xs" @click="remove(c.id)">{{ t('corrections.removeForGood') }}</button>
                <button class="btn btn-ghost btn-xs" @click="confirming = null">{{ t('common.keep') }}</button>
              </template>
              <button v-else class="btn btn-ghost btn-xs" :aria-label="t('corrections.removeOne', { sentence: !hidden(c) ? c.improved : c.kind === 'shadowing' ? c.title : c.original })" @click="confirming = c.id">
                {{ t('corrections.remove') }}
              </button>
            </div>

            <div v-if="store.results[c.id] && store.checking !== c.id && speaking !== c.id" class="text-sm" aria-live="polite">
              <p v-if="store.results[c.id].matched" class="font-medium text-success">{{ t('corrections.thatsIt') }}</p>
              <template v-else-if="isWriting">
                <p>
                  <span class="text-base-content/60">{{ t('drill.youWrote') }}</span>
                  <MarkedWords :pieces="store.results[c.id].marked ?? []" :named="revealed.has(c.id)" />
                </p>
                <!-- There can be another right way to put it, which only the learner can tell from the answer. -->
                <button v-if="revealed.has(c.id)" class="btn btn-ghost btn-xs mt-1" :disabled="busy" @click="store.countAnyway(c.id)">
                  {{ t('corrections.countWritten') }}
                </button>
              </template>
              <template v-else>
                <p>
                  <span class="text-base-content/60">{{ t('corrections.heard') }}</span> {{ store.results[c.id].heard }}
                  <template v-if="store.results[c.id].missing.length">
                    <span class="text-base-content/60">{{ t('corrections.missing') }}</span>
                    <strong class="text-primary"> {{ store.results[c.id].missing.join(', ') }}</strong>
                  </template>
                  <span v-else class="text-base-content/60">{{ t('corrections.wrongOrder') }}</span>
                </p>
                <button class="btn btn-ghost btn-xs mt-1" :disabled="busy" @click="store.countAnyway(c.id)">
                  {{ t('corrections.countIt') }}
                </button>
              </template>
            </div>
          </div>
        </li>
      </ul>
    </template>
  </main>
</template>
