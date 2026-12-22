<script setup lang="ts">
import { ref } from 'vue'
import { useSettingsStore } from '../stores/settings'

// Where the learner writes in the language practised. Enter hands the text in. The browser
// corrects nothing here: finding the mistakes is the practice.
defineProps<{ label: string; readonly?: boolean; maxlength?: number }>()
const emit = defineEmits<{ enter: [] }>()
const text = defineModel<string>({ required: true })

const settings = useSettingsStore()
const field = ref<HTMLTextAreaElement | null>(null)

// Enter that only finishes a syllable or a word being composed (Korean, Japanese, Chinese) hands
// nothing in; Safari tells that by the key code alone.
function enter(event: KeyboardEvent) {
  if (event.isComposing || event.keyCode === 229) return
  event.preventDefault()
  if (!event.repeat) emit('enter')
}

defineExpose({ focus: (options?: FocusOptions) => field.value?.focus(options) })
</script>

<template>
  <textarea
    ref="field"
    v-model="text"
    class="textarea w-full text-base"
    rows="2"
    :maxlength="maxlength ?? 500"
    :lang="settings.learning?.locale"
    :aria-label="label"
    :placeholder="label"
    :readonly="readonly"
    spellcheck="false"
    autocomplete="off"
    autocorrect="off"
    autocapitalize="off"
    @keydown.enter="enter"
  ></textarea>
</template>
