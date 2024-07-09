<template>
  <InputText
    :id="id"
    type="text"
    :modelValue="data"
    disabled
    :class="{ 'p-invalid': invalid }"
    class="tw-flex-1 tw-w-full"
  />
</template>
<script lang="ts" setup>
import InputText from 'primevue/inputtext'

defineProps({
  id: { type: String, required: true },
  data: { type: String, required: true },
  invalid: { type: Boolean, default: false },
})
</script>
