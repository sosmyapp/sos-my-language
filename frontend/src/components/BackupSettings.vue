<script setup lang="ts">
import { ref } from 'vue'
import { t } from '../i18n'
import { useBackupStore } from '../stores/backup'

const backup = useBackupStore()
// Off at first: the theme and the like suit one device and not another.
const withSettings = ref(false)

async function restore(event: Event) {
  const input = event.target as HTMLInputElement
  const text = await input.files?.[0]?.text()
  // Cleared, so that choosing the same file again imports it again.
  input.value = ''
  if (text !== undefined) await backup.restore(text, withSettings.value)
}
</script>

<template>
  <section class="card mt-4 bg-base-100 shadow-sm" aria-labelledby="backup">
    <div class="card-body gap-4">
      <div>
        <h2 id="backup" class="card-title">{{ t('backup.title') }}</h2>
        <p class="text-sm text-base-content/70">{{ t('backup.intro') }}</p>
      </div>
      <label class="flex cursor-pointer items-center gap-2 text-sm">
        <input v-model="withSettings" type="checkbox" class="checkbox checkbox-sm" :disabled="backup.busy" />
        {{ t('backup.settings') }}
      </label>
      <div class="flex flex-wrap items-center gap-2">
        <button type="button" class="btn" :disabled="backup.busy" @click="backup.save()">{{ t('backup.export') }}</button>
        <label class="btn focus-within:outline-2" :class="{ 'btn-disabled': backup.busy }">
          {{ t('backup.import') }}
          <input type="file" accept=".json,application/json" class="sr-only" :disabled="backup.busy" @change="restore" />
        </label>
        <span v-if="backup.busy" class="loading loading-spinner loading-sm" role="status" />
      </div>
      <div v-if="backup.added" role="status" class="alert alert-success alert-soft">{{ t('backup.added', { ...backup.added }) }}</div>
      <div v-if="backup.error" role="alert" class="alert alert-error alert-soft">{{ backup.error }}</div>
    </div>
  </section>
</template>
