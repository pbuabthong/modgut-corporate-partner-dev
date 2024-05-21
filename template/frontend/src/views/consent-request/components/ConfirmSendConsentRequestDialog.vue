<template>
  <Dialog
    v-model:visible="visible"
    type="warn"
    noLabel="common.cancel"
    yesLabel="common.confirm"
    @confirm="emit('confirm')"
  >
    <p class="tw-text-center tw-text-lg tw-font-bold">
      {{ t('instruction.confirmSendConsentRequest.confirm') }}
    </p>
    <div v-if="route.query.isWithdraw">
      <p class="tw-text-center my-2">
        {{
          route.query.channel == 'mobile'
            ? t('instruction.confirmSendConsentRequest.withdraw.mobile')
            : t('instruction.confirmSendConsentRequest.withdraw.email')
        }}
      </p>
    </div>
    <div v-else>
      <p class="tw-text-center my-2">
        {{
          route.query.channel == 'mobile'
            ? t('instruction.confirmSendConsentRequest.give.mobile')
            : t('instruction.confirmSendConsentRequest.give.email')
        }}
      </p>
    </div>
    <div class="tw-text-center tw-text-pri-800 tw-bg-slate-100 tw-text-lg tw-font-bold py-2 my-3">
      {{ props.destination }}
    </div>
    <p class="tw-text-center tw-font-medium">
      {{ t('title.customerName') }}: <span class="tw-font-bold">{{ identifier.fullname }}</span>
    </p>
    <p class="tw-text-center tw-font-medium">{{ t('title.hn') }}: {{ identifier.hn }}</p>
  </Dialog>
</template>
<script lang="ts" setup>
import { ref, computed } from 'vue'
import Dialog from '@/components/Dialog.vue'

import { useRoute } from 'vue-router'
const route = useRoute()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const visible = ref(false)
const emit = defineEmits(['confirm'])
const props = defineProps({
  destination: { type: String, required: true },
  useRegistrationPersist: { type: Boolean, default: false },
})

defineExpose({ visible })

// Customer Info --------------------------------------------------

import { ICustomerIdentifier } from '@/types/data'
import { customerRegistrationIdentifier, refreshCustomerStore } from '@/stores/customer'
import { getRegistrationPersist } from '@/stores/kit'

const identifier = computed<ICustomerIdentifier>(() => {
  if (props.useRegistrationPersist) {
    const persistedCustomerRegistration = getRegistrationPersist()?.customer
    if (persistedCustomerRegistration) {
      return {
        hn: persistedCustomerRegistration.hn,
        fullname: `${persistedCustomerRegistration.first_name} ${persistedCustomerRegistration.last_name}`,
      }
    }
  }
  return {
    hn: route.name != 'registerExisting' ? customerRegistrationIdentifier.value.hn : '',
    fullname: route.name != 'registerExisting' ? customerRegistrationIdentifier.value.fullname : '',
  }
})

async function initCustomer() {
  if (!identifier.value.hn && route.query.cid) {
    await refreshCustomerStore(parseInt(route.query.cid as string))
  }
}

initCustomer()
</script>
