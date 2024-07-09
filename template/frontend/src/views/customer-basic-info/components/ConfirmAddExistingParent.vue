<template>
  <Dialog v-model:visible="visible" type="warn">
    <div class="tw-text-center">
      <div class="tw-text-lg tw-font-medium">
        {{ t('instruction.confirmAddNewParent.title') }}
      </div>
      <div class="tw-flex tw-items-center">
        <label class="tw-mr-2 tw-mb-0 tw-mt-2 tw-w-44 tw-text-right">{{ t('title.parent') }}</label>
        <InputBox
          id="fullname"
          disabled
          readOnly
          :modelValue="props.parent ? getFullname(props.parent) : ''"
          type="text"
          class="tw-w-full tw-my-0"
        />
      </div>
      <div class="tw-flex tw-items-center">
        <label class="tw-mr-2 tw-mb-0 tw-mt-2 tw-w-44 tw-text-right">{{
          t('title.ofMinor')
        }}</label>
        <InputBox
          id="fullname"
          disabled
          readOnly
          :modelValue="props.customer ? getFullname(props.customer) : ''"
          type="text"
          class="tw-w-full tw-my-0"
        />
      </div>
      <div class="tw-flex tw-items-center tw-mt-2">
        <label class="tw-mr-2 tw-mb-0 tw-mt-2 tw-w-44 tw-text-right"
          >{{ t('title.relation') }}<span class="tw-text-red-500">*</span></label
        >
        <InputBox
          id="relation"
          v-model="relation"
          type="dropdown"
          :options="RELATION_CHOICES"
          :isI18n="true"
          class="tw-w-full tw-my-0 tw-text-left"
        />
      </div>
    </div>
    <template #action>
      <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
        <Button
          @click="visible = false"
          :label="t('common.cancel')"
          icon="fa-solid fa-caret-left"
          buttonType="leftSlash"
          rounded
          class="c-btn-slate"
        />
        <Button
          @click="handleAddExistingParent"
          :label="t('common.confirm')"
          icon="fa-solid fa-caret-right"
          :disabled="!relation || isLoading"
          :isLoading="isLoading"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </div>
    </template>
  </Dialog>
</template>

<script setup lang="ts">
import { ref, PropType } from 'vue'

import InputBox from '@/components/InputBox.vue'
import Dialog from '@/components/Dialog.vue'

const props = defineProps({
  customer: { type: Object as PropType<ICustomerProfile>, require: true },
  parent: { type: Object as PropType<IParentProfile>, require: true },
})
const emit = defineEmits(['success'])

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

import { useRoute } from 'vue-router'
const route = useRoute()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useName } from '@/composables/name'
const { getFullname } = useName()

const visible = ref(false)
defineExpose({ visible })

// Relation -------------------------------------------------------------------

import { RELATION_CHOICES } from '@/defaults'
import { ICustomerProfile, IParentProfile } from '@/types/data'

const relation = ref()

async function handleAddExistingParent() {
  // Prevent multiple submission
  if (isLoading.value) return
  setLoading(true)

  // For new minor and parent with existing account
  if (route.name === 'registerNewMinorBasicInfo') {
    return emit('success', {
      success: true,
      relation: relation.value,
      from: 'NewMinorExistingParent',
    })
  }
  // For minor try updating parent
  emit('success', { success: true, relation: relation.value, from: 'MinorUpdateParent' })
}

// ----------------------------------------------------------------------------
</script>
