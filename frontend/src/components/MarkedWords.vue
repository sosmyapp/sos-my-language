<script setup lang="ts">
import { t } from '../i18n'
import type { Piece } from '../stores/corrections'

// What the learner wrote, with the words that are not right underlined and a label where words
// are missing. `named`: the label names them, once the answer is shown.
defineProps<{ pieces: Piece[]; named?: boolean }>()
</script>

<template>
  <template v-for="(piece, i) in pieces" :key="i">
    {{ ' ' }}<span v-if="piece.right">{{ piece.text }}</span
    ><mark v-else-if="piece.text" class="bg-transparent font-semibold text-error underline decoration-wavy">{{ piece.text }}</mark
    ><span v-else class="badge badge-error badge-soft badge-sm">{{ named ? `+ ${piece.missing}` : t('corrections.gap') }}</span>
  </template>
</template>
