<template>
  <Dialog
    v-model:visible="visible"
    type="warn"
    noLabel="common.cancel"
    yesLabel="common.confirm"
    noIcon="fa-solid fa-xmark"
    yesIcon="fa-solid fa-check"
    @confirm="emit('confirm')"
  >
    <div class="tw-text-center">
      <div class="tw-mb-3 tw-font-medium tw-text-lg">
        {{ account?.first_name }} {{ account?.last_name }}
      </div>
      <div class="tw-my-3">
        {{
          t('instruction.confirmUpdateAccountStatus[0]', { status: t(statusKeyword).toLowerCase() })
        }}
      </div>
      <div class="tw-text-sm tw-text-slate-500">
        <template v-if="account?.is_active">
          {{ t('instruction.confirmUpdateAccountStatus[1]') }}
        </template>
        <template v-else>
          {{ t('instruction.confirmUpdateAccountStatus[2]') }}
        </template>
      </div>
    </div>
  </Dialog>
</template>
<script lang="ts" setup>
import { PropType, computed, ref } from 'vue'

import Dialog from '@/components/Dialog.vue'

import { IAccountProfile } from '@/types/data'

const props = defineProps({
  account: { type: Object as PropType<IAccountProfile> },
})

const emit = defineEmits(['confirm'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Visibility of the dialog -----------------------------------------------

const visible = ref(false)

defineExpose({ visible })

// ------------------------------------------------------------------------

// Status keyword ---------------------------------------------------------

const statusKeyword = computed(() => {
  if (props.account?.is_active) return 'common.close'
  return 'common.open'
})
</script>
