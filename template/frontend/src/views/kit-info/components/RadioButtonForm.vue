<template>
    <div class="tw-mt-5"> {{ data.question }}</div>
      <div v-for="(choice) in data.choices">
          <RadioButton
            v-model="data.answer"
            :name="data.question_name"
            :value="choice.value"
            :disabled="false"
            class="tw-mt-1"
          />
          <label for="q" class="tw-mb-0 tw-ml-2">{{ choice.label }}</label>
      </div>
</template>
<script lang="ts" setup>
import RadioButton from 'primevue/radiobutton'
import { useI18n } from 'vue-i18n'
import { PropType } from 'vue'
import { IQuestionnaire } from '@/types/data'
const { t } = useI18n()
defineProps({
  data: { type: Object as PropType<IQuestionnaire>, required: true }
})
</script>