<script setup lang="ts">
import { computed, reactive, ref, watch } from 'vue'
import { t } from '../i18n'
import { fileName } from '../markdown'
import { readingMarkdown, readingSheet, type ReadingParts } from '../readingSheet'
import { useReadingsStore } from '../stores/readings'
import type { Reading } from '../types'

// A text to read, saved to a file or printed: its words to learn, the text, and, when it was
// translated, its translation as a whole and sentence by sentence.
const props = defineProps<{ reading: Reading; language: string }>()

const store = useReadingsStore()
// The desktop app saves the PDF itself; in a browser the print dialog can.
const desktop = window.desktop
const failed = ref(false)

// Only a translation already on the page is exported: making it sends the text to the LLM, which
// is asked for with the switch on the page, never by exporting.
const translated = computed(
  () => store.translatedFor === props.reading.id && Object.keys(store.translations).length > 0,
)
const withTranslation = ref(store.showTranslation)
watch(
  () => store.showTranslation,
  (now) => (withTranslation.value = now),
)
const included = computed(() => translated.value && withTranslation.value)
const parts = reactive<ReadingParts>({ words: true, text: true, translation: true, pairs: true })

const headings = computed(() => ({
  words: t('reading.words'),
  text: t('reading.exportText'),
  translation: t('translation.label'),
  pairs: t('reading.exportPairs'),
}))
const sheet = computed(() =>
  readingSheet(props.reading, {
    translations: included.value ? store.translations : null,
    meanings: included.value ? store.meanings : null,
    parts,
  }),
)

function saveMarkdown() {
  const markdown = readingMarkdown(sheet.value, headings.value)
  const url = URL.createObjectURL(new Blob([markdown], { type: 'text/markdown;charset=utf-8' }))
  const link = document.createElement('a')
  link.href = url
  link.download = fileName(props.reading.title, 'md')
  link.click()
  // The download reads the file after the click.
  setTimeout(() => URL.revokeObjectURL(url), 60_000)
}

async function savePdf() {
  failed.value = false
  try {
    await desktop?.savePdf(fileName(props.reading.title, 'pdf'))
  } catch {
    failed.value = true
  }
}

function print() {
  window.print()
}
</script>

<template>
  <section class="mt-2 grid gap-2 rounded-box bg-base-100 p-3 text-sm" :aria-label="t('reading.export')">
    <div class="flex flex-wrap items-center gap-x-4 gap-y-2">
      <label class="label cursor-pointer gap-2">
        <input v-model="parts.words" type="checkbox" class="checkbox checkbox-sm" />
        {{ t('reading.words') }}
      </label>
      <label class="label cursor-pointer gap-2">
        <input v-model="parts.text" type="checkbox" class="checkbox checkbox-sm" />
        {{ t('reading.exportText') }}
      </label>
      <label class="label cursor-pointer gap-2">
        <input
          type="checkbox"
          class="checkbox checkbox-sm"
          :checked="included"
          :disabled="!translated"
          @change="withTranslation = ($event.target as HTMLInputElement).checked"
        />
        {{ t('translation.label') }}
      </label>
      <template v-if="included">
        <label class="label cursor-pointer gap-2">
          <input v-model="parts.translation" type="checkbox" class="checkbox checkbox-sm" />
          {{ t('reading.exportText') }} ({{ t('translation.label') }})
        </label>
        <label class="label cursor-pointer gap-2">
          <input v-model="parts.pairs" type="checkbox" class="checkbox checkbox-sm" />
          {{ t('reading.exportPairs') }}
        </label>
      </template>
      <span v-if="!translated" class="text-base-content/60">{{ t('export.needsTranslation') }}</span>
      <span v-else-if="included && store.untranslated" role="status" class="text-warning">
        {{ t('translation.untranslated', { n: store.untranslated }) }}
      </span>
    </div>
    <div class="flex flex-wrap gap-2">
      <button class="btn btn-sm" @click="saveMarkdown">{{ t('export.markdown') }}</button>
      <button v-if="desktop" class="btn btn-sm" @click="savePdf">{{ t('export.pdf') }}</button>
      <button class="btn btn-sm" @click="print">{{ t('export.print') }}</button>
    </div>
    <div v-if="failed" role="alert" class="alert alert-error alert-soft">{{ t('reading.exportFailed') }}</div>

    <Teleport to="body">
      <article class="print-sheet">
        <header>
          <h1 :lang="language">{{ sheet.title }}</h1>
          <p>{{ sheet.about }}</p>
        </header>
        <section v-if="sheet.words.length">
          <h2>{{ headings.words }}</h2>
          <dl class="words">
            <template v-for="w in sheet.words" :key="w.word">
              <dt :lang="language">{{ w.word }}</dt>
              <dd>{{ w.meaning }}</dd>
            </template>
          </dl>
        </section>
        <section v-if="sheet.text.length">
          <h2>{{ headings.text }}</h2>
          <p v-for="(paragraph, i) in sheet.text" :key="i" :lang="language">{{ paragraph }}</p>
        </section>
        <section v-if="sheet.translation.length">
          <h2>{{ headings.translation }}</h2>
          <p v-for="(paragraph, i) in sheet.translation" :key="i">{{ paragraph }}</p>
        </section>
        <section v-if="sheet.pairs.length">
          <h2>{{ headings.pairs }}</h2>
          <ol class="pairs">
            <li v-for="pair in sheet.pairs" :key="pair.id">
              <p :lang="language">{{ pair.text }}</p>
              <p v-if="pair.translation" class="translation">{{ pair.translation }}</p>
            </li>
          </ol>
        </section>
      </article>
    </Teleport>
  </section>
</template>
