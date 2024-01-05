<template>
  <div>
    <Container :title="t('title.customerInfoWithAffiliate')" bordered>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <InputBox
          v-model="formData.hn"
          id="hn"
          :label="t('title.hn')"
          type="text"
          :helpText="t('instruction.hnLength')"
          class="tw-col-span-12"
        />
        <InputBox
          v-model="affiliate.name"
          id="affiliate-name"
          :label="t('title.affiliate')"
          type="text"
          readOnly
          disabled
          class="tw-col-span-6"
        />
        <InputBox
          v-model="affiliate.location"
          id="affiliate-location"
          :label="t('title.affiliateLocation')"
          type="text"
          readOnly
          disabled
          class="tw-col-span-6"
        />
      </div>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed, ref } from 'vue'
import { ValidationError } from 'joi'

import Container from '@/components/Container.vue'
import InputBox from '@/components/InputBox.vue'

import { IAffiliate, ICustomerProfile } from '@/types/data'
import { AFFILIATE_FORM_INIT_STATE, CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/assets/default'

const props = defineProps({
  data: { type: Object as PropType<ICustomerProfile>, required: true },
  validationError: { type: Object as PropType<ValidationError> },
})
const emit = defineEmits(['update:data'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Customer Data --------------------------------------------------------

// Set initial data & update on props change
const formData = computed({
  get() {
    return props.data || JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE))
  },
  set(value) {
    emit('update:data', value)
  },
})

// ----------------------------------------------------------------------

// Affiliate Info -------------------------------------------------------

import { accountAuthStore } from '@/stores/auth'

import { useAffiliate } from '@/composables/affiliate'
const { getAffiliateInfo } = useAffiliate()

const affiliate = ref<IAffiliate>({ ...AFFILIATE_FORM_INIT_STATE })

// Get affiliate information from current user
async function initCurrentAffiliate() {
  const affiliateId = accountAuthStore.affiliate_id
  if (!affiliateId) return
  affiliate.value = await getAffiliateInfo(affiliateId)
}
initCurrentAffiliate()

// ----------------------------------------------------------------------
</script>
