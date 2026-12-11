<script setup lang="ts">
import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import LookupText from '../components/LookupText.vue'
import MorseSignal from '../components/MorseSignal.vue'
import ReadingExport from '../components/ReadingExport.vue'
import { useSpeech } from '../composables/useSpeech'
import { startedOn } from '../history'
import { t } from '../i18n'
import { isNative } from '../native'
import { useReadAloud } from '../readAloud'
import { useLookupStore } from '../stores/lookup'
import { useReadingsStore } from '../stores/readings'
import { useSettingsStore } from '../stores/settings'

// A text to read, whose words can be tapped (or held) to see what they mean and be saved. The
// words worth learning at its level are underlined in it and listed above it.
const props = defineProps<{ id: number }>()
const store = useReadingsStore()
const lookup = useLookupStore()
const route = useRoute()
const settings = useSettingsStore()
// The text's language, for the export to be read and printed in it.
const language = computed(() => settings.learning?.code ?? '')
const exporting = ref(false)
const text = ref<HTMLElement | null>(null)

const reading = computed(() => (store.current?.id === props.id ? store.current : null))
// The sentence a saved word was found in, when the page was opened from the word.
const wanted = computed(() => Number(route.query.sentence))
const sentences = computed(() => reading.value?.paragraphs.flat() ?? [])
// The text read aloud sentence by sentence, as a video's sentences are played: the sentence it is
// at stays marked, and reading goes on from there after a pause.
const reader = useReadAloud(useSpeech())
const at = computed(() => sentences.value[reader.place.value]?.id)
watch(
  sentences,
  (now) => {
    reader.load(now.map((s) => s.text))
    // Opened from a saved word: reading starts at its sentence.
    const found = now.findIndex((s) => s.id === wanted.value)
    if (found > 0) reader.step(found)
  },
  { immediate: true },
)

// The sentence being read is kept in sight.
watch(at, async (id) => {
  if (id === undefined || !reader.playing.value) return
  await nextTick()
  text.value?.querySelector(`[data-sentence="${id}"]`)?.scrollIntoView?.({ block: 'nearest', behavior: 'smooth' })
})

function toggle() {
  if (reader.playing.value) reader.pause()
  else reader.play()
}

// The translation of each sentence, shown under it as on a video's page; asked for the first
// time it is turned on for a reading.
const translated = computed(() => store.showTranslation && store.translatedFor === props.id)
watch(
  () => [store.showTranslation, reading.value?.id],
  () => {
    if (!store.showTranslation || !reading.value) return
    if (store.translatedFor === props.id && (store.translating || Object.keys(store.translations).length)) return
    void store.translate(props.id)
  },
  { immediate: true },
)

/** Looks up a word to learn in the first sentence it is in. */
function explain(event: MouseEvent, word: string) {
  const sentence = sentences.value.find((s) => s.text.toLowerCase().includes(word.toLowerCase()))
  if (!sentence) return
  const { left, right, top, bottom } = (event.currentTarget as HTMLElement).getBoundingClientRect()
  void lookup.lookUp(word, sentence.text, { left, right, top, bottom }, undefined, { readingLine: sentence.id })
}

onBeforeUnmount(() => reader.pause())

onMounted(async () => {
  await store.open(props.id)
  if (!Number.isInteger(wanted.value)) return
  await nextTick()
  text.value?.querySelector(`[data-sentence="${wanted.value}"]`)?.scrollIntoView?.({ block: 'center' })
})
</script>

<template>
  <main class="mx-auto max-w-3xl p-4 sm:p-6">
    <RouterLink class="link text-sm" :to="{ name: 'readings' }">{{ t('reading.all') }}</RouterLink>

    <div v-if="store.opening" class="flex justify-center py-16">
      <MorseSignal animated />
    </div>
    <div v-else-if="store.openError" role="alert" class="alert alert-error alert-soft mt-4">{{ store.openError }}</div>

    <article v-else-if="reading" class="mt-2">
      <header>
        <h1 class="text-2xl font-semibold">
          {{ reading.title }}
          <span class="badge badge-primary badge-soft badge-sm align-middle">{{ reading.level }}</span>
        </h1>
        <p class="text-sm text-base-content/70">{{ reading.topic }} · {{ startedOn(reading.created_at) }}</p>
      </header>

      <section v-if="reading.words.length" class="mt-4" :aria-label="t('reading.words')">
        <h2 class="text-sm font-medium text-base-content/70">{{ t('reading.words') }}</h2>
        <div class="mt-1 flex flex-wrap gap-2">
          <button
            v-for="word in reading.words"
            :key="word"
            type="button"
            data-lookup
            class="btn btn-soft btn-secondary btn-sm"
            @click="explain($event, word)"
          >
            {{ word }}
            <span v-if="translated && store.meanings[word]" class="font-normal text-base-content/60">{{ store.meanings[word] }}</span>
          </button>
        </div>
      </section>

      <div class="mt-3 flex flex-wrap items-center gap-2">
        <button type="button" class="btn btn-sm" :aria-label="t('play.previousSentence')" @click="reader.step(-1)">
          {{ t('play.previous') }}
        </button>
        <button type="button" class="btn btn-primary btn-sm" @click="toggle">
          {{ reader.playing.value ? t('play.pause') : reader.on.value ? t('reading.readAloud') : t('play.sentence') }}
        </button>
        <button type="button" class="btn btn-sm" :aria-label="t('play.nextSentence')" @click="reader.step(1)">
          {{ t('play.next') }}
        </button>
        <label class="label cursor-pointer gap-2 text-sm" :title="t('reading.playOnHint')">
          <input v-model="reader.on.value" type="checkbox" class="toggle toggle-sm" />
          {{ t('play.on') }}
        </label>
        <label class="label cursor-pointer gap-2 text-sm" :title="t('translation.hint')">
          <input v-model="store.showTranslation" type="checkbox" class="toggle toggle-sm" />
          {{ t('translation.label') }}
        </label>
        <!-- The Android app's pages can neither save a file nor print. -->
        <button v-if="!isNative()" class="btn btn-ghost btn-sm" :aria-expanded="exporting" @click="exporting = !exporting">
          {{ t('reading.export') }}
        </button>
        <p class="text-xs text-base-content/60">{{ t('reading.tapHint') }}</p>
      </div>

      <ReadingExport v-if="exporting" :reading="reading" :language="language" />

      <p v-if="store.showTranslation && store.translating" class="mt-2 flex items-center gap-2 text-sm text-base-content/60">
        <MorseSignal animated /> {{ t('translation.translating') }}
      </p>
      <div v-else-if="store.showTranslation && store.translateError" role="alert" class="alert alert-error alert-soft mt-2">
        {{ store.translateError }}
        <button class="btn btn-sm" @click="store.translate(reading.id)">{{ t('common.tryAgain') }}</button>
      </div>
      <div v-else-if="translated && store.untranslated" role="status" class="alert alert-warning alert-soft mt-2">
        {{ t('translation.untranslated', { n: store.untranslated }) }}
        <button class="btn btn-sm" @click="store.translate(reading.id)">{{ t('common.tryAgain') }}</button>
      </div>

      <div ref="text" class="card card-border mt-2 bg-base-100">
        <div class="card-body gap-4 text-lg leading-relaxed">
          <p v-for="(paragraph, p) in reading.paragraphs" :key="p">
            <template v-for="(s, i) in paragraph" :key="s.id"
              ><span
                :data-sentence="s.id"
                :class="[
                  s.id === at ? 'rounded bg-secondary/15' : '',
                  translated && store.translations[s.id] ? 'mb-2 flex flex-col' : '',
                ]"
                ><LookupText :text="s.text" :reading-line="s.id" :learn="reading.words" /><span
                  v-if="translated && store.translations[s.id]"
                  class="text-sm text-base-content/60"
                  >{{ store.translations[s.id] }}</span
                ></span
              >{{ i < paragraph.length - 1 ? ' ' : '' }}</template
            >
          </p>
        </div>
      </div>
    </article>
  </main>
</template>
