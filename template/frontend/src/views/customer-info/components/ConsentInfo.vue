<template>
    <div v-if="consentFile">
      <iframe id="consent" :src="consentFile" class="tw-w-full tw-aspect-video"></iframe>
      <div class="tw-mt-6">
        <div class="tw-grid tw-grid-cols-2 tw-gap-6">
          <InputBox
            id="consent-number-given"
            :modelValue="consentInfo.amount"
            :label="t('title.consentNumberGiven')"
            :disabled="true"
          />
          <InputBox
            id="consent-method"
            :modelValue="consentInfo.consent_destination"
            :label="t('title.consentType')"
            :disabled="true"
          />
          <InputBox
            id="consent-date"
            :modelValue="consentInfo.consent_date"
            :label="t('date.consent')"
            :disabled="true"
          />
          <InputBox
            id="consent-advisor"
            :modelValue="consentInfo.requester"
            :label="t('title.consentRequester')"
            :disabled="true"
          />         
        </div>
        <div class="tw-text-center tw-mt-5 tw-hidden">
            <Button
              @click="toggleWithdrawConsent"
              :label="t('title.consentWithdraw')"
              icon="fa-solid fa-times"
              size="large"
              class="c-btn-tri-light"
            />
        </div>
      </div>
    </div>
    <div v-else>
      <ConsentWarningDialog
        ref="consentWarningDialog"
        @giveConsent="router.push({ name: 'consentTypes' })"
      />
    </div>
    <Dialog
        v-model:visible="confirming"
        type="warning"
        noLabel="common.cancel"
        yesLabel="common.confirm"
        :disabled="!confirmSent"
        @confirm="withdrawConsent"
      >
        <div class="tw-text-center">
          <div class="tw-mb-6">
            {{ t('instruction.confirmWithdrawConsentByStaff[0]') }}
            <span class="tw-font-medium">{{accountAuthStore.first_name}} {{ accountAuthStore.last_name }}</span
            ><br />
            {{ t('instruction.confirmWithdrawConsentByStaff[1]') }} <span class="tw-font-medium">{{ customer_name }}</span>
            <br />
            {{ t('instruction.confirmWithdrawConsentByStaff[2]') }}
            <br />
            {{ t('instruction.confirmWithdrawConsentByStaff[3]') }}
          </div>
          <div class="tw-mt-6">
            <Checkbox inputId="confirm-sent" v-model="confirmSent" :binary="true" class="tw-mr-2" />
            <label for="confirm-sent" class="tw-mb-0">{{ t('common.confirm') }}</label>
          </div>
        </div>
      </Dialog>
  
      <Dialog
        v-model:visible="confirming_2"
        type="success"
        noLabel="common.cancel"
        yesLabel="common.save"
        :disabled="!confirmSent"
        @confirm=""
      >
        <div class="tw-text-center">
          <div class="tw-mb-6">
            {{ msgFromBackEnd }}
          </div>
        </div>
        <template #action>
          <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
            <Button
              @click=""
              :label="t('common.close')"
              icon="fa-solid fa-xmark"
              rounded
              buttonType="leftSlash"
              class="c-btn-slate"
            />
          </div>
        </template>
      </Dialog>
      <Dialog
        v-model:visible="success"
        type="success"
        noLabel="common.cancel"
        yesLabel="common.save"
        :disabled="!confirmSent"
        @confirm="router.push({ query: { section: 'info' } })"
      >
        <div class="tw-text-center">
          <div class="tw-mb-6">
            {{ t('success.successWithdrawnConsent') }}
          </div>
        </div>
        <template #action>
          <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
            <Button
            @click="router.push({ query: { section: 'info' } })"
              :label="t('common.close')"
              icon="fa-solid fa-xmark"
              rounded
              buttonType="leftSlash"
              class="c-btn-slate"
            />
          </div>
        </template>
      </Dialog>
  </template>
  <script lang="ts" setup>
  import Dialog from '@/components/Dialog.vue'
  import Checkbox from 'primevue/checkbox'
  import { accountAuthStore } from '@/stores/auth'
  import { ref, onMounted } from 'vue'
  import axios from 'axios'
  import { getCSRFConfig } from '@/utils/auth'
  import { IConsentInfo } from '@/types/data'
  import { CONSENT_INFO_INIT_STATE } from '@/assets/default'
  import Button from '@/components/Button.vue'
  import InputBox from '@/components/InputBox.vue'
  import ConsentWarningDialog from '../../register-kit/components/ConsentWarningDialog.vue'
  import { useI18n } from 'vue-i18n'
  const { t } = useI18n()
  import { useRouter, useRoute } from 'vue-router'
  const router = useRouter()
  import dayjs from 'dayjs'
  const route = useRoute()
  
  const consentInfo = ref<IConsentInfo>({ ...CONSENT_INFO_INIT_STATE })
  const consentFile = ref()
  const consentWarningDialog = ref({
    visible: false
  })
  const confirming = ref(false)
  const confirming_2 = ref(false)
  const confirmSent = ref(false)
  const success = ref(false)
  async function getConsentInfo() {
    try {
      const result = await axios({
        method: 'GET',
        url: `/api/consent/info`,
        params: { user_id: route.params.id, test_kit_code: route.params.code },
      })
      if(!result.data.hasOwnProperty('msg')) {
        consentInfo.value = {
        amount: result.data.amount,
        consent_date: dayjs(result.data.consent_date).format('DD/MM/YYYY'),
        consent_destination: result.data.destination,
        type: result.data.type,
        requester: result.data.requester,
      }
      consentFile.value = `http://${import.meta.env.VITE_WEB_URL}/api/consent/files/${result.data.file_path}`
      }
    
  
    } catch (error) {
      console.log(error)
      console.log(`Error getting consent info.`)
    }
  }
  
  async function getActiveConsent() {
    try {
      const params = { user_id: route.params.id, test_kit_code: route.params.code }
      const result = await axios.get('/api/consent/is_active', { params })
      consentWarningDialog.value.visible = !result.data.is_active
    } catch (error) {
      console.error(`Error getting active consent: ${error}`)
    }
  }
  
  function toggleWithdrawConsent() {
    confirming.value = true
  }
  
  async function withdrawConsent() {
    try {
      const body = {  
          customer_id: route.params.id,
      }
      const result = await axios.post('/api/consent/consent_withdrawal', body, getCSRFConfig())
      let backEndMsg = result.data.msg_i18n
      if (backEndMsg == 'success.succssSendingNoti2Customer2WithdrawnConsent') {
        success.value = true
      }
      confirming_2.value = true
      msgFromBackEnd.value = t(`${backEndMsg}`)
    } catch (error) {
      // TODO: Handle error
      console.log(`Error withdraw consent.`)
    }
  }
  const msgFromBackEnd = ref('')
  onMounted(() =>{ 
    getConsentInfo()
    getActiveConsent()
    
})
  
  const props = defineProps({
    customer_name: { type: String, default: '' },
  })
  </script>