<script setup lang="ts">
import { computed, nextTick, onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import LookupText from '../components/LookupText.vue'
import MorseSignal from '../components/MorseSignal.vue'
import { startedOn } from '../history'
import { t } from '../i18n'
import { useLookupStore } from '../stores/lookup'
import { useReadingsStore } from '../stores/readings'

// A text to read, whose words can be tapped (or held) to see what they mean and be saved. The
// words worth learning at its level are underlined in it and listed above it.
const props = defineProps<{ id: number }>()
const store = useReadingsStore()
const lookup = useLookupStore()
const route = useRoute()
const text = ref<HTMLElement | null>(null)

const reading = computed(() => (store.current?.id === props.id ? store.current : null))
// The sentence a saved word was found in, when the page was opened from the word.
const wanted = computed(() => Number(route.query.sentence))
const sentences = computed(() => reading.value?.paragraphs.flat() ?? [])

/** Looks up a word to learn in the first sentence it is in. */
function explain(event: MouseEvent, word: string) {
  const sentence = sentences.value.find((s) => s.text.toLowerCase().includes(word.toLowerCase()))
  if (!sentence) return
  const { left, right, top, bottom } = (event.currentTarget as HTMLElement).getBoundingClientRect()
  void lookup.lookUp(word, sentence.text, { left, right, top, bottom }, undefined, { readingLine: sentence.id })
}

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
          </button>
        </div>
      </section>

      <p class="mt-3 text-xs text-base-content/60">{{ t('reading.tapHint') }}</p>

      <div ref="text" class="card card-border mt-2 bg-base-100">
        <div class="card-body gap-4 text-lg leading-relaxed">
          <p v-for="(paragraph, p) in reading.paragraphs" :key="p">
            <template v-for="(s, i) in paragraph" :key="s.id"
              ><span :data-sentence="s.id" :class="s.id === wanted ? 'rounded bg-primary/10' : ''"
                ><LookupText :text="s.text" :reading-line="s.id" :learn="reading.words" /></span
              >{{ i < paragraph.length - 1 ? ' ' : '' }}</template
            >
          </p>
        </div>
      </div>
    </article>
  </main>
</template>
