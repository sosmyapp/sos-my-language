<script setup lang="ts">
import { onMounted, ref, watch } from 'vue'
import { useRouter } from 'vue-router'
import MorseSignal from '../components/MorseSignal.vue'
import { startedOn } from '../history'
import { t } from '../i18n'
import { LEVELS, useSettingsStore } from '../stores/settings'
import { useReadingsStore } from '../stores/readings'
import type { Level } from '../types'

// The texts written to read, and the form that has one written on a topic at a level.
const store = useReadingsStore()
const settings = useSettingsStore()
const router = useRouter()

const topic = ref('')
// The learner's level, until they choose another for this text.
const level = ref<Level>(settings.level || 'A2')
watch(
  () => settings.level,
  (saved) => {
    if (saved) level.value = saved
  },
)
// The reading whose "Delete" was pressed once; deleting takes a second press.
const confirming = ref<number | null>(null)

async function write() {
  const reading = await store.write(topic.value, level.value)
  if (!reading) return
  topic.value = ''
  void router.push({ name: 'reading', params: { id: reading.id } })
}

// A text on a topic from any area of life, taken at random, for words beyond the exam.
async function writeAnything() {
  const reading = await store.writeAnything(level.value)
  if (reading) void router.push({ name: 'reading', params: { id: reading.id } })
}

async function remove(id: number) {
  await store.remove(id)
  confirming.value = null
}

onMounted(() => store.load())
</script>

<template>
  <main class="mx-auto max-w-3xl p-4 sm:p-6">
    <h1 class="text-2xl font-semibold">{{ t('nav.reading') }}</h1>
    <p class="text-sm text-base-content/70">{{ t('readings.intro', { language: settings.learningName }) }}</p>

    <form class="card card-border mt-4 bg-base-100" @submit.prevent="write">
      <div class="card-body gap-3 p-4">
        <div class="flex flex-wrap gap-2">
          <select v-model="level" class="select w-auto" :aria-label="t('settings.level')">
            <option v-for="l in LEVELS" :key="l" :value="l">{{ t(`level.${l}`) }}</option>
          </select>
          <input
            v-model="topic"
            class="input grow basis-56"
            maxlength="300"
            required
            :placeholder="t('readings.topicPlaceholder')"
            :aria-label="t('readings.topic')"
          />
          <button class="btn btn-primary" type="submit" :disabled="store.writing || !topic.trim()">{{ t('readings.write') }}</button>
        </div>

        <div class="flex flex-wrap items-center gap-2">
          <div class="join" role="radiogroup" :aria-label="t('readings.scope')">
            <button
              v-for="scope in (['exam', 'any'] as const)"
              :key="scope"
              type="button"
              role="radio"
              :aria-checked="store.scope === scope"
              class="btn join-item btn-xs"
              :class="store.scope === scope ? 'btn-secondary' : 'btn-ghost bg-base-200'"
              @click="store.scope = scope"
            >
              {{ scope === 'exam' ? t('readings.scopeExam') : t('readings.scopeAny') }}
            </button>
          </div>
          <button class="btn btn-ghost btn-sm" type="button" :disabled="store.suggesting || store.writing" @click="store.suggest(level)">
            {{ t('readings.suggest') }}
          </button>
          <button class="btn btn-ghost btn-sm" type="button" :disabled="store.suggesting || store.writing" @click="writeAnything">
            {{ t('readings.writeAnything') }}
          </button>
          <MorseSignal v-if="store.suggesting" animated />
          <button
            v-for="s in store.suggestions"
            :key="s"
            type="button"
            class="btn btn-sm rounded-full"
            :class="s === topic ? 'btn-primary' : 'btn-soft'"
            @click="topic = s"
          >
            {{ s }}
          </button>
        </div>
        <div v-if="store.suggestError" role="alert" class="alert alert-error alert-soft">{{ store.suggestError }}</div>

        <p v-if="store.writing" class="flex items-center gap-2 text-sm text-base-content/60">
          <MorseSignal animated /> {{ t('readings.writing') }}
        </p>
        <div v-if="store.writeError" role="alert" class="alert alert-error alert-soft">{{ store.writeError }}</div>
      </div>
    </form>

    <div v-if="store.loading" class="flex justify-center py-16">
      <MorseSignal animated />
    </div>
    <template v-else>
      <div v-if="store.error" role="alert" class="alert alert-error alert-soft mt-4">{{ store.error }}</div>
      <p v-if="!store.readings.length && !store.error" class="mt-6 text-base-content/70">{{ t('readings.none') }}</p>

      <ul class="mt-4 grid gap-3">
        <li v-for="r in store.readings" :key="r.id" class="card card-border bg-base-100">
          <div class="card-body flex-row flex-wrap items-center gap-3 p-4">
            <RouterLink class="grow basis-64" :to="{ name: 'reading', params: { id: r.id } }">
              <h2 class="card-title text-lg">
                {{ r.title }}
                <span class="badge badge-primary badge-soft badge-sm shrink-0">{{ r.level }}</span>
              </h2>
              <p class="text-sm text-base-content/60">{{ r.topic }} · {{ startedOn(r.created_at) }}</p>
            </RouterLink>
            <template v-if="confirming === r.id">
              <button class="btn btn-error btn-sm" @click="remove(r.id)">{{ t('common.deleteForGood') }}</button>
              <button class="btn btn-ghost btn-sm" @click="confirming = null">{{ t('common.keep') }}</button>
            </template>
            <button v-else class="btn btn-ghost btn-sm" :aria-label="t('readings.delete', { title: r.title })" @click="confirming = r.id">
              {{ t('common.delete') }}
            </button>
          </div>
        </li>
      </ul>
    </template>
  </main>
</template>
