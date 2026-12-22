<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { useRouter } from 'vue-router'
import MorseSignal from '../components/MorseSignal.vue'
import { startedOn } from '../history'
import { t, tc } from '../i18n'
import { LEVELS, useSettingsStore } from '../stores/settings'
import { useWritingsStore } from '../stores/writings'
import type { Level } from '../types'
import { lengthAsked } from '../writing'

// The tasks and the texts written for them, and the form that has a new task made.
const store = useWritingsStore()
const settings = useSettingsStore()
const router = useRouter()

const topic = ref('')
// The learner's level, until they choose another for this task.
const level = ref<Level>(settings.level || 'A2')
watch(
  () => settings.level,
  (saved) => {
    if (saved) level.value = saved
  },
)
const exam = computed(() => store.levels.find((l) => l.level === level.value))
const free = computed(() => store.scope === 'free')
const tasks = computed(() => (free.value ? exam.value?.free : exam.value?.tasks) ?? [])
const task = ref(0) // Its place among the tasks shown.
// The kinds of free writing are the same at every level, the tasks of the exams are not.
watch([level, () => store.scope], ([, scope], [, before]) => {
  if (scope !== before || !free.value) task.value = 0
})
watch([level, task, () => store.scope], () => store.forgetSuggestions())
// Whether the learner writes without a task: the only kind without a length.
const anything = computed(() => free.value && tasks.value[task.value]?.least === 0)
const busy = computed(() => store.making || store.suggesting)
// The text whose "Delete" was pressed once; deleting takes a second press.
const confirming = ref<number | null>(null)

const asked = (least: number, most: number | null) =>
  t(store.unit === 'characters' ? 'writings.characters' : 'writings.words', { n: lengthAsked(least, most) })

async function make() {
  const writing = await store.make(level.value, task.value, anything.value ? '' : topic.value)
  if (!writing) return
  topic.value = ''
  void router.push({ name: 'writing', params: { id: writing.id } })
}

async function remove(id: number) {
  await store.remove(id)
  confirming.value = null
}

onMounted(() => {
  store.forgetSuggestions()
  void store.load()
})
</script>

<template>
  <main class="mx-auto max-w-3xl p-4 sm:p-6">
    <h1 class="text-2xl font-semibold">{{ t('nav.writing') }}</h1>
    <p class="text-sm text-base-content/70">
      {{ t(free ? 'writings.introFree' : 'writings.intro', { language: settings.learningName }) }}
    </p>

    <div v-if="store.loading" class="flex justify-center py-16">
      <MorseSignal animated />
    </div>
    <template v-else>
      <form v-if="exam" class="card card-border mt-4 bg-base-100" @submit.prevent="make">
        <div class="card-body gap-3 p-4">
          <div class="join" role="radiogroup" :aria-label="t('writings.scope')">
            <button
              v-for="scope in (['exam', 'free'] as const)"
              :key="scope"
              type="button"
              role="radio"
              :aria-checked="store.scope === scope"
              class="btn join-item btn-sm"
              :class="store.scope === scope ? 'btn-secondary' : 'btn-ghost bg-base-200'"
              :disabled="busy"
              @click="store.scope = scope"
            >
              {{ scope === 'exam' ? t('writings.scopeExam') : t('writings.scopeFree') }}
            </button>
          </div>
          <div class="flex flex-wrap items-center gap-2">
            <select v-model="level" class="select w-auto" :aria-label="t('settings.level')" :disabled="busy">
              <option v-for="l in LEVELS" :key="l" :value="l">{{ t(`level.${l}`) }}</option>
            </select>
            <span v-if="!free" class="text-sm text-base-content/70">{{ exam.exam }}</span>
          </div>
          <p v-if="!free && !exam.in_exam" class="text-sm text-base-content/70">{{ t('writings.notExam') }}</p>

          <fieldset class="grid gap-2" :class="free ? 'sm:grid-cols-2' : ''" :aria-label="t('writings.task')" :disabled="busy">
            <label
              v-for="(choice, i) in tasks"
              :key="`${store.scope}-${i}`"
              class="flex cursor-pointer items-center gap-3 rounded-box border p-3"
              :class="i === task ? 'border-primary bg-primary/5' : 'border-base-300'"
            >
              <input v-model="task" type="radio" name="task" class="radio radio-primary radio-sm" :value="i" />
              <span class="grow">
                <span class="font-medium">{{ tc(choice.kind) }}</span>
                <span v-if="choice.part" class="text-sm text-base-content/60"> · {{ choice.part }}</span>
              </span>
              <span v-if="choice.least" class="text-right text-sm text-base-content/60">
                {{ asked(choice.least, choice.most)
                }}<template v-if="choice.minutes"> · {{ t('writings.minutes', { n: choice.minutes }) }}</template>
              </span>
            </label>
          </fieldset>

          <div v-if="anything" class="flex flex-wrap items-center gap-2">
            <p class="grow basis-56 text-sm text-base-content/70">{{ t('writings.anythingHint') }}</p>
            <button class="btn btn-primary" type="submit" :disabled="busy">{{ t('writings.start') }}</button>
          </div>
          <template v-else>
            <div class="flex flex-wrap gap-2">
              <input
                v-model="topic"
                class="input grow basis-56"
                maxlength="300"
                :placeholder="t('writings.topic')"
                :aria-label="t('writings.topic')"
                aria-describedby="topic-hint"
                :disabled="store.making"
              />
              <button class="btn btn-primary" type="submit" :disabled="busy">{{ t(free ? 'writings.getIdea' : 'writings.get') }}</button>
            </div>
            <p id="topic-hint" class="text-xs text-base-content/60">{{ t('writings.topicHint') }}</p>
            <div v-if="free" class="flex flex-wrap items-center gap-2">
              <button class="btn btn-ghost btn-sm" type="button" :disabled="busy" @click="store.suggest(level, task)">
                {{ t('readings.suggest') }}
              </button>
              <MorseSignal v-if="store.suggesting" animated />
              <button
                v-for="s in store.suggestions"
                :key="s"
                type="button"
                class="btn btn-sm h-auto min-h-8 rounded-full py-1"
                :class="s === topic ? 'btn-primary' : 'btn-soft'"
                :disabled="store.making"
                @click="topic = s"
              >
                {{ s }}
              </button>
            </div>
            <div v-if="store.suggestError" role="alert" class="alert alert-error alert-soft">{{ store.suggestError }}</div>
          </template>
          <p v-if="store.making && !anything" class="flex items-center gap-2 text-sm text-base-content/60">
            <MorseSignal animated /> {{ t(free ? 'writings.makingIdea' : 'writings.making') }}
          </p>
          <div v-if="store.makeError" role="alert" class="alert alert-error alert-soft">{{ store.makeError }}</div>
        </div>
      </form>

      <div v-if="store.error" role="alert" class="alert alert-error alert-soft mt-4">{{ store.error }}</div>
      <p v-if="!store.writings.length && !store.error" class="mt-6 text-base-content/70">{{ t('writings.none') }}</p>

      <ul class="mt-4 grid gap-3">
        <li v-for="w in store.writings" :key="w.id" class="card card-border bg-base-100">
          <div class="card-body flex-row flex-wrap items-center gap-3 p-4">
            <RouterLink class="grow basis-64" :to="{ name: 'writing', params: { id: w.id } }">
              <h2 class="card-title text-lg">
                {{ w.title || tc(w.kind) }}
                <span class="badge badge-primary badge-soft badge-sm shrink-0">{{ w.level }}</span>
                <span v-if="!w.done" class="badge badge-warning badge-soft badge-sm shrink-0">{{ t('writings.draft') }}</span>
              </h2>
              <p class="text-sm text-base-content/60">{{ tc(w.kind) }} · {{ startedOn(w.created_at) }}</p>
            </RouterLink>
            <template v-if="confirming === w.id">
              <button class="btn btn-error btn-sm" @click="remove(w.id)">{{ t('common.deleteForGood') }}</button>
              <button class="btn btn-ghost btn-sm" @click="confirming = null">{{ t('common.keep') }}</button>
            </template>
            <button v-else class="btn btn-ghost btn-sm" :aria-label="t('readings.delete', { title: w.title || tc(w.kind) })" @click="confirming = w.id">
              {{ t('common.delete') }}
            </button>
          </div>
        </li>
      </ul>
    </template>
  </main>
</template>
