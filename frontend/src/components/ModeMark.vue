<script setup lang="ts">
import { t } from '../i18n'
import type { Mode } from '../types'

// Whether something was practised by speaking or by writing.
defineProps<{ mode: Mode }>()
</script>

<template>
  <span :title="t(mode === 'writing' ? 'mode.writing' : 'mode.speaking')">
    <span aria-hidden="true">{{ mode === 'writing' ? '✏️' : '🎤' }}</span>
    <span class="sr-only">{{ t(mode === 'writing' ? 'mode.writing' : 'mode.speaking') }}</span>
  </span>
</template>
