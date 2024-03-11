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
        {{ t('template', { th: affiliate?.name_th, en: affiliate?.name_en }) }}
      </div>
      <div class="tw-my-3">
        {{
          t('instruction.confirmUpdateAffiliateStatus[0]', {
            status: t(statusKeyword).toLowerCase(),
          })
        }}
      </div>
      <div class="tw-text-sm tw-text-slate-500">
        <template v-if="affiliate?.is_active">
          {{ t('instruction.confirmUpdateAffiliateStatus[1]') }}
        </template>
        <template v-else>
          {{ t('instruction.confirmUpdateAffiliateStatus[2]') }}
        </template>
      </div>
    </div>
  </Dialog>
</template>
<script lang="ts" setup>
import { PropType, computed, ref } from 'vue'

import Dialog from '@/components/Dialog.vue'

import { IAffiliate } from '@/types/data'

const props = defineProps({
  affiliate: { type: Object as PropType<IAffiliate> },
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
  if (props.affiliate?.is_active) return 'common.close'
  return 'common.open'
})
</script>
