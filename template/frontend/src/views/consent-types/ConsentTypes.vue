<template>
  <div class="tw-relative">
    <div class="tw-flex xl:tw-absolute">
      <RequestList
        :isWithdraw="isWithdraw"
        :isActive="isActive"
        :isPartnerCustomer="isPartnerCustomer"
        :parentIsPartnerCustomer="parentIsPartnerCustomer"
        :isMinorCustomer="isMinorCustomer"
      />
    </div>
    <div class="tw-flex tw-flex-row-reverse md:tw-absolute md:tw-right-0 md:tw-top-0">
      <CurrentRegistrationInfo linebreak />
    </div>
    <div class="tw-py-12">
      <div class="sm:tw-text-2xl tw-text-xl tw-font-medium tw-text-center tw-mb-12">
        <div v-html="getTitle"></div>
      </div>
      <div
        class="tw-flex sm:tw-flex-row tw-flex-col tw-items-center sm:tw-items-stretch tw-justify-center sm:tw-gap-12 tw-gap-6"
      >
        <JumboButton
          @click="
            router.push({
              name: 'consentRequest',
              query: { channel: 'mobile', ...route.query },
            })
          "
          :label="t('title.mobile')"
        >
          <i class="fa-solid fa-comment-sms tw-text-6xl"></i>
        </JumboButton>
        <JumboButton
          @click.native="
            router.push({ name: 'consentRequest', query: { channel: 'email', ...route.query } })
          "
          :label="t('title.email')"
          outlined
        >
          <i class="fa-solid fa-envelope tw-text-6xl"></i>
        </JumboButton>
      </div>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { ref, computed } from 'vue'

import JumboButton from '@/components/JumboButton.vue'
import RequestList from '@/views/register/components/RequestList.vue'
import CurrentRegistrationInfo from '@/views/register/components/CurrentRegistrationInfo.vue'
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

// --------------------------------------------------------------------------

import axios from 'axios'

const isWithdraw = ref(false)
const isActive = ref(false)
const isPartnerCustomer = ref(false)
const parentIsPartnerCustomer = ref(false)
const isMinorCustomer = ref(false)

async function initConsentAndPerm() {
  isWithdraw.value = route.query.isWithdraw === 'true'
  if (
    route.query.isActive == undefined &&
    route.query.isPartnerCustomer == undefined &&
    route.query.parentIsPartnerCustomer == undefined
  ) {
    const params = { customer_id: route.query.cid }
    const customerPermission = await axios.get('/api/partner-customer/is-permitted', { params })

    isActive.value = customerPermission.data.is_active
    isPartnerCustomer.value = customerPermission.data.is_partner_customer
    parentIsPartnerCustomer.value = customerPermission.data.parent_is_partner_customer
    isMinorCustomer.value = parentIsPartnerCustomer.value != undefined
  } else {
    isActive.value = route.query.isActive === 'true'
    isPartnerCustomer.value = route.query.isPartnerCustomer === 'true'
    parentIsPartnerCustomer.value = route.query.parentIsPartnerCustomer === 'true'
    isMinorCustomer.value = route.query.isMinorCustomer === 'true'
  }
}

initConsentAndPerm()

const getTitle = computed(() => {
  if (isWithdraw.value) {
    return t('instruction.chooseWithdrawConsentTypes')
  } else if (isActive.value && !isPartnerCustomer.value) {
    return `${t('instruction.chooseconsentTypes[1]')}<br>${t('instruction.chooseconsentTypes[2]')}`
  } else if (!isActive.value && !isPartnerCustomer.value) {
    return `${t('instruction.chooseconsentTypes[1]')}<br>${t(
      'instruction.chooseconsentTypes[2]'
    )} ${t('instruction.chooseconsentTypes[3]')}`
  } else if (!isActive.value && isPartnerCustomer.value) {
    return `${t('instruction.chooseconsentTypes[0]')}`
  }
})
</script>
