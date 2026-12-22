<script setup lang="ts">
import { computed } from 'vue'
import LookupText from './LookupText.vue'
import { t } from '../i18n'
import type { Verdict, Writing, WritingFeedback } from '../types'

// What the model said of a text handed in: how the task was done, the corrections, and an example.
const props = defineProps<{ writing: Writing; feedback: WritingFeedback }>()

const COLORS: Record<Verdict, string> = { met: 'badge-success', partly: 'badge-warning', missed: 'badge-error' }
const ASPECTS = ['structure', 'style', 'vocabulary', 'grammar'] as const
const notes = computed(() => [
  ...props.feedback.points.map((p) => ({ ...p, name: props.writing.task.points[p.number - 1], learned: true })),
  ...ASPECTS.map((aspect) => ({ ...props.feedback[aspect], name: t(`writing.${aspect}`), learned: false })),
])
</script>

<template>
  <section class="mt-6" :aria-label="t('writing.feedback')">
    <h2 class="text-xl font-semibold">{{ t('writing.feedback') }}</h2>
    <p class="mt-1">{{ feedback.summary }}</p>
    <p class="mt-1 text-xs text-base-content/60">{{ t('writing.byAI') }}</p>

    <ul class="mt-3 grid gap-2">
      <li v-for="(note, i) in notes" :key="i" class="card card-border bg-base-100">
        <div class="card-body gap-1 p-3 text-sm">
          <div class="flex items-start justify-between gap-2">
            <h3 class="font-medium"><LookupText v-if="note.learned" :text="note.name" /><template v-else>{{ note.name }}</template></h3>
            <span class="badge badge-soft badge-sm shrink-0" :class="COLORS[note.verdict]">{{ t(`writing.${note.verdict}`) }}</span>
          </div>
          <p class="text-base-content/70">{{ note.note }}</p>
        </div>
      </li>
    </ul>

    <h3 class="mt-6 text-lg font-semibold">{{ t('nav.corrections') }}</h3>
    <p v-if="!feedback.corrections.length" class="text-sm text-base-content/70">{{ t('writing.noCorrections') }}</p>
    <template v-else>
      <RouterLink class="link text-sm text-base-content/70" :to="{ name: 'corrections' }">{{ t('writing.correctionsHint') }}</RouterLink>
      <ul class="mt-2 grid gap-2">
        <li v-for="(fix, i) in feedback.corrections" :key="i" class="card card-border bg-base-100">
          <div class="card-body gap-1 p-3 text-sm">
            <p class="text-base-content/60 line-through">{{ fix.original }}</p>
            <p class="font-medium text-success"><LookupText :text="fix.improved" /></p>
            <p class="text-base-content/70">{{ fix.explanation }}</p>
          </div>
        </li>
      </ul>
    </template>

    <template v-if="feedback.example.length">
      <h3 class="mt-6 text-lg font-semibold">{{ t(writing.free ? 'writing.rewritten' : 'writing.example') }}</h3>
      <div class="card card-border mt-2 bg-base-100">
        <div class="card-body gap-3 leading-relaxed">
          <p v-for="(paragraph, p) in feedback.example" :key="p">
            <template v-for="(s, i) in paragraph" :key="i"><LookupText :text="s" />{{ i < paragraph.length - 1 ? ' ' : '' }}</template>
          </p>
        </div>
      </div>
    </template>
  </section>
</template>
