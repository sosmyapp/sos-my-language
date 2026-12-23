<script setup lang="ts">
// How far the update of the Android app is, once the learner has chosen to install it.
import { t } from '../i18n'
import { useUpdateStore } from '../stores/update'

const update = useUpdateStore()
</script>

<template>
  <div v-if="update.status === 'downloading'">
    <p class="text-sm">{{ t('update.downloading') }} {{ update.progress }}%</p>
    <progress class="progress progress-primary w-full" :value="update.progress" max="100" :aria-label="t('update.downloading')"></progress>
  </div>
  <div v-else-if="update.status === 'installing'" role="status" class="alert alert-info alert-soft">{{ t('update.installing') }}</div>
  <div v-else-if="update.status === 'failed'" role="alert" class="alert alert-error alert-soft">{{ t('update.failed') }}</div>
</template>
