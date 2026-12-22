<script setup lang="ts">
import { t } from '../i18n'
import { useSettingsStore } from '../stores/settings'
import type { Mode } from '../types'

// Whether sentences are practised by saying or by writing them; the choice is shared by the
// pages that offer both, and remembered. `mode` is that of what is shown, where it may be another
// one: a saved conversation goes on as it was held.
defineProps<{ disabled?: boolean; mode?: Mode }>()

const settings = useSettingsStore()
const MODES = [
  { mode: 'speaking', icon: '🎤', text: 'mode.speaking' },
  { mode: 'writing', icon: '✏️', text: 'mode.writing' },
] as const
</script>

<template>
  <div class="join" role="group" :aria-label="t('mode.label')">
    <button
      v-for="m in MODES"
      :key="m.mode"
      type="button"
      class="btn join-item btn-sm"
      :class="(mode ?? settings.mode) === m.mode ? 'btn-primary' : 'bg-base-100'"
      :aria-pressed="(mode ?? settings.mode) === m.mode"
      :disabled="disabled && (mode ?? settings.mode) !== m.mode"
      @click="!disabled && settings.mode !== m.mode && settings.setMode(m.mode)"
    >
      <span aria-hidden="true">{{ m.icon }}</span> {{ t(m.text) }}
    </button>
  </div>
</template>
