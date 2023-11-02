<template>
  <div>
    <iframe id="consent" :src="consentFile" class="tw-w-full tw-aspect-video"></iframe>
    <div class="tw-mt-6">
      <Message v-if="success" severity="success" :closable="false">
        {{ t('success.givenConsent') }}
      </Message>
      <div class="tw-grid sm:tw-grid-cols-2 tw-grid-cols-1 tw-gap-6">
        <InputBox
          id="consent-date"
          :modelValue="preFillConsent.consent_date"
          :label="t('date.consent')"
          :disabled="true"
        />
        <InputBox
          id="consent-giver"
          :modelValue="preFillConsent.consent_giver"
          :label="t('title.sign')"
          :disabled="true"
        />
      </div>
      <div class="tw-text-right tw-mt-6">
        <Button
          @click="toggleConfirmConsent"
          :label="t('title.consentGive')"
          icon="fa-solid fa-check"
          size="large"
          class="c-btn-emerald"
        />
      </div>
    </div>
    <!-- Dialiog #1: Confirm to give consent -->
    <Dialog
      v-model:visible="confirming"
      type="warning"
      noLabel="common.cancel"
      yesLabel="common.confirm"
      :disabled="!confirmSent"
      @confirm="createConsent"
    >
      <div class="tw-text-center">
        <div class="tw-mb-6">
          {{ t('instruction.confirmConsentByCustomer[0]') }}
          <span class="tw-font-medium">{{ preFillConsent.consent_giver }}</span
          ><br />
          {{ t('instruction.confirmConsentByCustomer[1]') }}<br />
        </div>
        <div class="tw-mt-6">
          <Checkbox inputId="confirm-sent" v-model="confirmSent" :binary="true" class="tw-mr-2" />
          <label for="confirm-sent" class="tw-mb-0">{{ t('common.confirm') }}</label>
        </div>
      </div>
    </Dialog>
    <!-- Dialiog #2: Close Success or already have consent messgage then redirect to view consent -->
    <Dialog
      v-model:visible="confirming_2"
      type="success"
      noLabel="common.cancel"
      yesLabel="common.save"
      :disabled="!confirmSent"
      @confirm="go2ViewConsent"
    >
      <div class="tw-text-center">
        <div class="tw-mb-6">
          {{ msgFromBackEnd }}
        </div>
      </div>
      <template #action>
        <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
          <Button
            @click="go2ViewConsent"
            :label="t('common.close')"
            icon="fa-solid fa-xmark"
            rounded
            buttonType="leftSlash"
            class="c-btn-slate"
          />
        </div>
      </template>
    </Dialog>
  </div>
</template>

<script lang="ts" setup>
import { ref } from 'vue'
import Message from 'primevue/message'
import Checkbox from 'primevue/checkbox'
import Dialog from '@/components/Dialog.vue'
import Button from '@/components/Button.vue'
import InputBox from '@/components/InputBox.vue'
import { getCSRFConfig } from '@/utils/auth'
import { getFullname } from '@/utils/profile'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()
import axios from 'axios'
import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

// States
const confirming = ref(false)
const confirming_2 = ref(false)
const consentFile = ref()
consentFile.value = '/consent/adult_th.pdf'

const consent_giver = ref('')
async function decryptURL() {
  try {
    const result = await axios({
      method: 'GET',
      url: `/api/consent/url`,
      params: {
        uidb64: route.params.uidb64,
        token: route.params.token,
        contact: route.params.contact,
        consent_type: route.params.consent_type,
        staff_id: route.params.staff_id,
      },
    })
    customer_id.value = result.data.uid
    consent_destination.value = result.data.contact
    consent_type.value = result.data.consent_type
    staff_id.value = result.data.staff_id
    consent_giver.value = getFullname({first_name: result.data.customer_info.first_name,  middle_name: result.data.customer_info.middle_name, last_name: result.data.customer_info.last_name})
  } catch (error) {
    console.log(error)
    console.log(`Error getting specific customer info.`)
  }
}

async function initialGetCustomerInfo() {
  await decryptURL()
}

initialGetCustomerInfo()
const customer_id = ref('')
const staff_id = ref('')
const consent_destination = ref('')
const consent_type = ref('')
const preFillConsent = ref({
  consent_date: new Date().toLocaleDateString('en-GB', {
    day: 'numeric',
    month: 'numeric',
    year: 'numeric',
  }),
  consent_giver: consent_giver,
})
// Confirmation Modal
const confirmSent = ref(false)

// On success consent
const success = ref(false)

function toggleConfirmConsent() {
  confirming.value = true
}
async function createConsent() {
  try {
    const body = {  
        customer_id: customer_id.value,
        consent_type: consent_type.value,
        consent_destination: consent_destination.value,
        staff_id: staff_id.value, 
    }
    const result = await axios.post('/api/consent/consent', body, getCSRFConfig())

    let backEndMsg = result.data.msg_i18n
    if (backEndMsg == 'success.givenConsent') {
      success.value = true
    }
    confirming_2.value = true
    msgFromBackEnd.value = t(`${backEndMsg}`)
  } catch (error) {
    // TODO: Handle error
    console.log(`Error creating consent.`)
  }
}
const msgFromBackEnd = ref('')
function go2ViewConsent() {
  router.push({ name: 'viewCustomerConsent', params: { customer_id: customer_id.value } })
}
</script>
