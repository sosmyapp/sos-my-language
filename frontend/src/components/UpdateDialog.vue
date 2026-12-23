<script setup lang="ts">
// Offers a newer version of the Android app, as the app opens.
import { onMounted, onUnmounted, ref, watch } from 'vue'
import { onBack } from '../back'
import { t } from '../i18n'
import { useUpdateStore } from '../stores/update'
import UpdateProgress from './UpdateProgress.vue'

const update = useUpdateStore()
const dialog = ref<HTMLDialogElement>()
let removeBack = () => {}

function show(shown: boolean) {
  removeBack()
  removeBack = () => {}
  if (!shown) return dialog.value?.close()
  dialog.value?.showModal()
  removeBack = onBack(() => {
    update.later()
    return true
  })
}
watch(() => update.shown, show, { flush: 'post' })
onMounted(() => show(update.shown))
onUnmounted(() => removeBack())

// Closed by the browser itself, as with the Escape key.
function closed() {
  if (update.shown) update.later()
}
</script>

<template>
  <dialog ref="dialog" class="modal" aria-labelledby="update-title" @close="closed">
    <div v-if="update.offer" class="modal-box">
      <h2 id="update-title" class="text-lg font-semibold">{{ t('update.title', { version: update.offer.version }) }}</h2>
      <p class="mt-2 text-sm text-base-content/70">{{ t('update.body') }}</p>
      <a class="link mt-2 mb-4 inline-block text-sm" :href="update.offer.notes" target="_blank" rel="noreferrer">{{ t('update.notes') }}</a>
      <UpdateProgress />
      <div class="modal-action">
        <button class="btn" @click="update.later()">{{ update.status === 'downloading' ? t('common.cancel') : t('update.later') }}</button>
        <button class="btn btn-primary" :disabled="update.status === 'downloading'" @click="update.install()">{{ t('update.install') }}</button>
      </div>
    </div>
  </dialog>
</template>
