<template>
  <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
    {{ displayMessage.message }}
  </Message>
</template>
<script lang="ts" setup>
import { IDisplayMessage } from '@/types'
import Message from 'primevue/message'
import { PropType } from 'vue'

defineProps({
  displayMessage: { type: Object as PropType<IDisplayMessage>, required: true },
})
</script>
