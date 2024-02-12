<template>
  <div>
    <div v-if="displayMessage.isShown" class="tw-text-center tw-text-slate-500 tw-py-16">
      <i class="fa-solid fa-circle-exclamation fa-5x tw-mb-6"></i>
      <div class="tw-font-medium tw-text-lg">{{ displayMessage.message }}</div>
    </div>
    <LoadingScreen v-else-if="isLoading" />
    <Quesionnaire v-else :customer="customer" :hashCode="(route.query.htid as string)" />
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import Quesionnaire from '@/views/kit-info/components/Questionnaire.vue'
import LoadingScreen from '@/components/built-in/LoadingScreen.vue'

import { testKitRegistrationStore } from '@/stores/kit'
import { ICustomerProfile, ITestKitRelatedInfo } from '@/types/data'
import { CUSTOMER_PROFILE_FORM_INIT_STATE, INITIAL_DISPLAY_STATE } from '@/assets/default'
import { IDisplayMessage } from '@/types'

import { useRoute } from 'vue-router'
const route = useRoute()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Data ----------------------------------------------------

import axios, { AxiosError } from 'axios'

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(true)

const customer = ref<ICustomerProfile>({ ...CUSTOMER_PROFILE_FORM_INIT_STATE })

const displayMessage = ref<IDisplayMessage>({ ...INITIAL_DISPLAY_STATE })

async function getRegistrationData() {
  const hashCode = route.query.htid as string
  try {
    // Check if `testKitRegistrationStore` is valid
    if (testKitRegistrationStore.customer.id) {
      Object.assign(customer.value, testKitRegistrationStore.customer)
      return
    }
    // Otherwise, get the registration data from the server
    if (!hashCode) throw new Error('error.invalidHashCode')
    const params = { params: { hash_code: hashCode } }
    const result = await axios.get('/api/kit/info', params)
    const registrationData = result.data as ITestKitRelatedInfo
    Object.assign(customer.value, registrationData.customer)
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    } else if (error instanceof Error) {
      displayMessage.value.message = t(error.message)
    } else {
      displayMessage.value.message = t('error.unknown')
    }
    displayMessage.value.isShown = true
  } finally {
    setLoading(false)
  }
}
getRegistrationData()

// ---------------------------------------------------------
</script>
