<template>
  <div>
    <Container :title="t('title.healthInfo')" type="2Columns" bordered>
      <template #left>
        <div class="tw-mb-6">
          <label class="tw-font-medium">{{ t('title.healthUnderlyingDiseases') }}</label>
          <div class="tw-flex tw-items-center tw-gap-6">
            <div>
              <RadioButton
                v-model="having.underlyingDiseases"
                inputId="disease-true"
                name="disease"
                :value="true"
                :disabled="!editable"
              />
              <label for="disease-true" class="tw-mb-0 tw-ml-2">{{ t('common.have') }}</label>
            </div>
            <div>
              <RadioButton
                v-model="having.underlyingDiseases"
                inputId="disease-false"
                name="disease"
                :value="false"
                :disabled="!editable"
              />
              <label for="disease-false" class="tw-mb-0 tw-ml-2">{{ t('common.notHave') }}</label>
            </div>
          </div>
        </div>
        <template v-if="having.underlyingDiseases">
          <div v-for="(en, th) in health.underlyingDiseases" class="tw-mb-2">
            <Checkbox
              v-model="haveList.underlyingDiseases"
              :inputId="en"
              :value="en"
              name="underlyingDiseases"
              :disabled="!editable"
            />
            <label :for="en" class="tw-mb-0 tw-ml-3 tw-capitalize">{{
              t('template', { en, th })
            }}</label>
          </div>
          <div class="tw-mb-2">
            <Checkbox
              v-model="havingOther.underlyingDiseases"
              inputId="disease-other"
              :binary="true"
              :disabled="!editable"
            />
            <label for="disease-other" class="tw-mb-0 tw-ml-3 tw-capitalize">
              {{ t('common.other') }}
            </label>
            <InputBox
              v-if="havingOther.underlyingDiseases"
              v-model="otherInput.underlyingDiseases"
              type="tags"
              id="underlyingDiseases-other-input"
              :tags="otherList.underlyingDiseases"
              :placeholder="!haveUnderlying ? t('instruction.inputUnderlying') : undefined"
              @onPressEnter="handleOtherInput"
              @onTagRemove="handleOtherRemove"
            />
          </div>
        </template>
      </template>
      <template #right>
        <div class="tw-mb-6">
          <label class="tw-font-medium">{{ t('title.healthAbnormalities') }}</label>
          <div class="tw-flex tw-items-center tw-gap-6">
            <div>
              <RadioButton
                v-model="having.abnormalities"
                inputId="abnormal-true"
                name="abnormal"
                :value="true"
                :disabled="!editable"
              />
              <label for="abnormal-true" class="tw-mb-0 tw-ml-2">{{ t('common.have') }}</label>
            </div>
            <div>
              <RadioButton
                v-model="having.abnormalities"
                inputId="abnormal-false"
                name="abnormal"
                :value="false"
                :disabled="!editable"
              />
              <label for="abnormal-false" class="tw-mb-0 tw-ml-2">{{ t('common.notHave') }}</label>
            </div>
          </div>
        </div>
        <template v-if="having.abnormalities">
          <div v-for="(en, th) in health.abnormalities" class="tw-mb-2">
            <Checkbox
              v-model="haveList.abnormalities"
              :inputId="en"
              :value="en"
              name="abnormalities"
              :disabled="!editable"
            />
            <label :for="en" class="tw-mb-0 tw-ml-3 tw-capitalize">{{
              t('template', { en, th })
            }}</label>
          </div>
          <div class="tw-mb-2">
            <Checkbox
              v-model="havingOther.abnormalities"
              inputId="abnormal-other"
              :binary="true"
              :disabled="!editable"
            />
            <label for="abnormal-other" class="tw-mb-0 tw-ml-3 tw-capitalize">
              {{ t('common.other') }}
            </label>
            <InputBox
              v-if="havingOther.abnormalities"
              v-model="otherInput.abnormalities"
              type="tags"
              id="abnormalities-other-input"
              :tags="otherList.abnormalities"
              :placeholder="!haveAbnormalities ? t('instruction.inputAbnormalities') : undefined"
              @onPressEnter="handleOtherInput"
              @onTagRemove="handleOtherRemove"
            />
          </div>
        </template>
      </template>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { computed, reactive } from 'vue'

import Checkbox from 'primevue/checkbox'
import RadioButton from 'primevue/radiobutton'
import Container from '@/components/Container.vue'
import InputBox from '@/components/InputBox.vue'

defineProps({
  // TODO data: { type: Object as PropType<ICustomerProfile>, required: true },
  editable: { type: Boolean, default: false },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Health data
import health from '../configs/health.json'
import { ICustomerHealth } from '@/types/data'
const haveList = reactive<ICustomerHealth>({ underlyingDiseases: [], abnormalities: [] })
const otherList = reactive<ICustomerHealth>({ underlyingDiseases: [], abnormalities: [] })
const haveUnderlying = computed(() => !!otherList.underlyingDiseases.length)
const haveAbnormalities = computed(() => !!otherList.abnormalities.length)

// TODO Update back to FALSE
const having = reactive({ underlyingDiseases: true, abnormalities: true })
const havingOther = reactive({ underlyingDiseases: false, abnormalities: true })

const otherInput = reactive({ underlyingDiseases: undefined, abnormalities: undefined })
function handleOtherInput(e: KeyboardEvent) {
  const target = e.target as HTMLInputElement
  const key = target.id.split('-')[0] as keyof typeof otherInput
  if (!target.value) return
  if (otherList[key].includes(target.value)) return
  otherList[key].push(target.value)
  otherInput[key] = undefined
}
function handleOtherRemove(_: string, index: number, id: string) {
  const key = id.split('-')[0] as keyof ICustomerHealth
  otherList[key].splice(index, 1)
}
</script>
