<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import LookupText from '../components/LookupText.vue'
import MorseSignal from '../components/MorseSignal.vue'
import WritingFeedback from '../components/WritingFeedback.vue'
import { startedOn } from '../history'
import { t, tc } from '../i18n'
import { useSettingsStore } from '../stores/settings'
import { useWritingsStore } from '../stores/writings'
import { clock, lengthAsked, lengthOf } from '../writing'

// One task: what to write, the text, and once it is handed in, the feedback on it.
const props = defineProps<{ id: number }>()
const store = useWritingsStore()
const settings = useSettingsStore()

const writing = computed(() => (store.current?.id === props.id ? store.current : null))
const checking = computed(() => store.checking === props.id)
const inOwn = ref(false) // Whether the task is shown in the learner's own language.

const text = ref('')
const written = computed(() => lengthOf(text.value, writing.value?.unit ?? 'words'))
const length = (n: string | number) =>
  t(writing.value?.unit === 'characters' ? 'writings.characters' : 'writings.words', { n })

// The draft is saved a moment after the last key, and at once when the learner turns away.
const saved = ref(false)
let waiting: ReturnType<typeof setTimeout> | undefined
function typed() {
  saved.value = false
  clearTimeout(waiting)
  waiting = setTimeout(save, 1000)
}
async function save() {
  if (waiting === undefined) return
  clearTimeout(waiting)
  waiting = undefined
  const draft = text.value
  if ((await store.save(props.id, draft)) && draft === text.value) saved.value = true
}
const hidden = () => {
  if (document.hidden) void save()
}

async function handIn() {
  clearTimeout(waiting)
  waiting = undefined
  saved.value = false
  stopTimer()
  await store.handIn(props.id, text.value)
}

// The time the exam gives for the task, counted down when the learner wants it.
const timed = ref(false)
const left = ref(0)
let ticking: ReturnType<typeof setInterval> | undefined
function stopTimer() {
  clearInterval(ticking)
  timed.value = false
}
function toggleTimer() {
  if (timed.value) return stopTimer()
  const end = Date.now() + (writing.value?.minutes ?? 0) * 60_000
  const tick = () => (left.value = (end - Date.now()) / 1000)
  tick()
  timed.value = true
  ticking = setInterval(tick, 500)
}

watch(writing, (now) => (text.value = now?.text ?? ''), { immediate: true })
onMounted(() => {
  document.addEventListener('visibilitychange', hidden)
  void store.open(props.id)
})
onBeforeUnmount(() => {
  document.removeEventListener('visibilitychange', hidden)
  clearInterval(ticking)
  void save()
})
</script>

<template>
  <main class="mx-auto max-w-3xl p-4 sm:p-6">
    <RouterLink class="link text-sm" :to="{ name: 'writings' }">{{ t('writing.all') }}</RouterLink>

    <div v-if="store.opening" class="flex justify-center py-16">
      <MorseSignal animated />
    </div>
    <div v-else-if="store.openError && !writing" role="alert" class="alert alert-error alert-soft mt-4">{{ store.openError }}</div>

    <article v-else-if="writing" class="mt-2">
      <header>
        <h1 class="text-2xl font-semibold">
          {{ writing.title || tc(writing.kind) }}
          <span class="badge badge-primary badge-soft badge-sm align-middle">{{ writing.level }}</span>
        </h1>
        <p class="text-sm text-base-content/70">
          {{ tc(writing.kind) }}<template v-if="writing.part"> · {{ writing.exam }}, {{ writing.part }}</template> ·
          {{ startedOn(writing.created_at) }}
        </p>
      </header>

      <section v-if="writing.task.instructions.length" class="card card-border mt-4 bg-base-100" :aria-label="t('writings.task')">
        <div class="card-body gap-3">
          <label v-if="writing.task.own" class="label cursor-pointer gap-2 self-end text-sm">
            <input v-model="inOwn" type="checkbox" class="toggle toggle-sm" />
            {{ t('writing.own') }}
          </label>
          <p v-if="inOwn && writing.task.own" class="whitespace-pre-line text-base-content/70">{{ writing.task.own }}</p>
          <p>
            <template v-for="(s, i) in writing.task.instructions" :key="i"
              ><LookupText :text="s" />{{ i < writing.task.instructions.length - 1 ? ' ' : '' }}</template
            >
          </p>
          <ol v-if="writing.task.points.length" class="list-decimal pl-6">
            <li v-for="(point, i) in writing.task.points" :key="i"><LookupText :text="point" /></li>
          </ol>
          <div v-if="writing.task.material.length" class="rounded-box bg-base-200 p-4">
            <h2 class="text-sm font-medium text-base-content/70">{{ t('writing.material') }}</h2>
            <p v-for="(paragraph, p) in writing.task.material" :key="p" class="mt-2">
              <template v-for="(s, i) in paragraph" :key="i"
                ><LookupText :text="s" />{{ i < paragraph.length - 1 ? ' ' : '' }}</template
              >
            </p>
          </div>
          <div v-if="writing.task.table.length" class="overflow-x-auto rounded-box bg-base-200 p-2">
            <table class="table table-sm">
              <tbody>
                <tr v-for="(row, i) in writing.task.table" :key="i">
                  <th scope="row" class="font-normal"><LookupText :text="row.label" /></th>
                  <td class="text-right"><LookupText :text="row.value" /></td>
                </tr>
              </tbody>
            </table>
          </div>
          <div v-if="writing.task.pictures.length" class="rounded-box bg-base-200 p-4">
            <h2 class="text-sm font-medium text-base-content/70">{{ t('writing.pictures') }}</h2>
            <ol class="mt-1 list-decimal pl-6">
              <li v-for="(picture, i) in writing.task.pictures" :key="i">{{ picture }}</li>
            </ol>
          </div>
        </div>
      </section>

      <section class="mt-4">
        <div class="flex flex-wrap items-center justify-between gap-2">
          <h2 class="font-medium">{{ t('writing.yours') }}</h2>
          <div v-if="!writing.feedback" class="flex items-center gap-3 text-sm">
            <span v-if="timed" class="font-medium tabular-nums" :class="left <= 0 ? 'text-error' : ''" role="timer">
              {{ left > 0 ? clock(left) : t('writing.timeUp') }}
            </span>
            <label v-if="writing.minutes" class="label cursor-pointer gap-2">
              <input type="checkbox" class="toggle toggle-sm" :checked="timed" :disabled="checking" @change="toggleTimer" />
              {{ t('writing.timer') }} ({{ t('writings.minutes', { n: writing.minutes }) }})
            </label>
          </div>
        </div>

        <div v-if="writing.feedback" class="card card-border mt-2 bg-base-100">
          <p class="card-body whitespace-pre-wrap leading-relaxed" :lang="settings.learning?.locale">{{ writing.text }}</p>
        </div>
        <!-- The browser corrects nothing here: finding the mistakes is the practice. -->
        <textarea
          v-else
          v-model="text"
          class="textarea mt-2 w-full text-base leading-relaxed"
          rows="12"
          maxlength="20000"
          :lang="settings.learning?.locale"
          :aria-label="t('writing.yours')"
          :placeholder="t('drill.writeIn', { language: settings.learningName })"
          :readonly="checking"
          spellcheck="false"
          autocomplete="off"
          autocorrect="off"
          autocapitalize="off"
          @input="typed"
          @blur="save"
        ></textarea>

        <div class="mt-2 flex flex-wrap items-center gap-3 text-sm">
          <span>
            <strong class="tabular-nums">{{ length(written) }}</strong>
            <span v-if="writing.least" class="text-base-content/60"> / {{ lengthAsked(writing.least, writing.most) }}</span>
          </span>
          <template v-if="!writing.feedback">
            <span v-if="saved" class="text-base-content/60">{{ t('writing.saved') }}</span>
            <button class="btn btn-primary ml-auto" :disabled="store.checking !== null || !text.trim()" @click="handIn">
              {{ t('writing.getFeedback') }}
            </button>
          </template>
        </div>
        <p v-if="checking" class="mt-2 flex items-center gap-2 text-sm text-base-content/60">
          <MorseSignal animated /> {{ t('writing.checking') }}
        </p>
        <div v-if="store.checkError || store.saveError" role="alert" class="alert alert-error alert-soft mt-2">
          {{ store.checkError || store.saveError }}
        </div>
      </section>

      <WritingFeedback v-if="writing.feedback" :writing="writing" :feedback="writing.feedback" />
    </article>
  </main>
</template>
