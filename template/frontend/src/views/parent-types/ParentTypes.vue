<template>
  <div class="tw-relative">
    <div class="tw-py-12">
      <div class="sm:tw-text-2xl tw-text-xl tw-font-medium tw-text-center tw-mb-12">
        {{ t('instruction.selectParentType[0]') }}<br />
        {{ t('instruction.selectParentType[1]') }}
      </div>
      <div
        class="tw-flex sm:tw-flex-row tw-flex-col tw-items-center sm:tw-items-stretch tw-justify-center sm:tw-gap-12 tw-gap-6"
      >
        <JumboButton
          @click="
            router.push({
              name: 'registerNewParent',
              query: { ...route.query },
            })
          "
        >
          <i class="fa-solid fa-children tw-text-6xl"></i>
          <template #label>
            <div>
              <p>{{ t('title.addOrSelectParent[0]') }}</p>
              <p>{{ t('title.addOrSelectParent[1]') }}</p>
            </div>
          </template>
        </JumboButton>
        <JumboButton
          @click.native="router.push({ name: 'consentTypes', query: { ...route.query } })"
          outlined
        >
          <i class="fa-solid fa-user tw-text-6xl"></i>
          <template #label>
            <div>
              <!-- TODO: Show real name and ID Number -->
              <p>{{ existingParent?.fullname }}</p>
              <div class="tw-text-base tw-mt-2">
                <p>{{ t('title.citizenId') }}</p>
                <p>{{ existingParent?.identification_card_number }}</p>
              </div>
            </div>
          </template>
        </JumboButton>
      </div>
    </div>
  </div>
</template>

<script lang="ts" setup>
import { ref } from 'vue'
import JumboButton from '@/components/JumboButton.vue'

// Customer Data
import { useCustomer } from '@/composables/customer'
const { getCustomerInfo } = useCustomer()
import { ICustomerProfile } from '@/types/data'

import axios from 'axios'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { IExistingCustomerDT } from '@/types/data'
const formData = ref<ICustomerProfile>()
const existingParent = ref<IExistingCustomerDT>()

// Get customer information from API
async function initCustomerInfo() {
  const cid = parseInt(route.query.cid as string)
  // Fetch customer info
  const result = await axios.get('/api/partner-customer/info', { params: { customer_id: cid } })
  formData.value = result.data

  if (formData.value && formData.value.parent_id) {
    const result = await axios.get('/api/customer_account/parent', { params: { cid } })
    existingParent.value = result.data
  }
}

initCustomerInfo()
</script>
