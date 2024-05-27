<template>
  <PartnerInfo :partnerInfo="partnerStore" :logoUrl="partnerLogoUrl" />
  <Container :title="''">
    <template #headerRight v-if="checkRightToAccess(['edit_web_config'])">
      <Button
        v-if="route.name === 'setting'"
        @click="router.push({ name: 'editSetting', query: { section: 'website' } })"
        :label="t('action.edit')"
        icon="fa-solid fa-edit"
        buttonType="rightSlash"
        rounded
        class="c-btn-pri"
      ></Button>
      <div v-else class="tw-flex tw-gap-3">
        <Button
          @click="handleCancel"
          :label="t('common.cancel')"
          icon="fa-solid fa-multiply"
          buttonType="rightSlash"
          rounded
          class="c-btn-slate"
        ></Button>
        <Button
          @click="submitConfig"
          :label="t('common.save')"
          icon="fa-solid fa-save"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        ></Button>
      </div>
    </template>
    <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
      {{ displayMessage.message }}
    </Message>
    <WorkflowSetting
      v-model:data="partnerInfo"
      :isEditing="route.name === 'editSetting'"
      v-model:validationState="validationState"
    />
  </Container>
</template>
<script setup lang="ts">
import { ref, watch } from 'vue'

import Container from '@/components/Container.vue'
import Button from '@/components/Button.vue'
import PartnerInfo from './PartnerInfo.vue'
import WorkflowSetting from './WorkflowSetting.vue'
import Message from 'primevue/message'

import { IPartner } from '@/types/data'
import { PARTNER_INFO_INIT_STATE } from '@/defaults/partner'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useError } from '@/composables/error'
const {
  getResponseErrorMessage,
  validationError,
  validationState,
  initValidationState,
  resetValidationState,
} = useError()

import { useDirty } from '@/composables/dirty'
const { clearDirty } = useDirty()

import { useToast } from '@/composables/toast'
const { showToast } = useToast()

// Partner Info and Logo ---------------------------------

import { partnerStore, partnerLogoUrl } from '@/stores/partner.ts'
import { validateWebConfig } from '../validators/webConfig'
import { checkRightToAccess, getCSRFConfig } from '@/utils/auth'

const partnerInfo = ref<IPartner>({ ...PARTNER_INFO_INIT_STATE })

function resetPartnerInfo() {
  partnerInfo.value = JSON.parse(JSON.stringify(partnerStore.value))
}

watch(
  () => partnerStore.value,
  () => (partnerInfo.value = JSON.parse(JSON.stringify(partnerStore.value))),
  { immediate: true }
)

// --------------------------------------------------------

// Validation ---------------------------------------------

const dataKeys = Object.keys(PARTNER_INFO_INIT_STATE)
initValidationState(dataKeys)

// --------------------------------------------------------

// Submit -------------------------------------------------

import axios, { AxiosError } from 'axios'
import { ValidationError } from 'joi'

function submitConfig() {
  try {
    // Reset old validation state
    resetValidationState()
    // Validation
    const validation = validateWebConfig(partnerInfo.value as IPartner)
    if (validation.error) throw validation.error
    displayMessage.value.isShown = false
    saveConfig()
    clearDirty()
    return router.push({ name: 'setting', query: route.query })
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof ValidationError) {
      validationError.value = error
      displayMessage.value.message = t('error.invalidWebConfig')
    } else {
      //TODO: better handle
      console.error(error)
    }
    displayMessage.value.isShown = true
  }
}

async function saveConfig() {
  try {
    const body = {
      B1_email_notification_language: partnerInfo.value.B1_email_notification_language,
      B2_noti_recipient_org: partnerInfo.value.B2_noti_recipient_org,
      B2_1_noti_from_modgut_to_partner_email:
        partnerInfo.value.B2_1_noti_from_modgut_to_partner_email,
      B2_2_noti_from_modgut_to_partner_doctor:
        partnerInfo.value.B2_2_noti_from_modgut_to_partner_doctor,
      B4_1_noti_from_affiliate_to_partner_required:
        partnerInfo.value.B4_1_noti_from_affiliate_to_partner_required,
      B4_2_noti_from_affiliate_to_partner_email:
        partnerInfo.value.B4_2_noti_from_affiliate_to_partner_email,
    }
    const result = await axios.put(`/api/partner/config`, body, getCSRFConfig())
    if (!result.data.notified) return
    showToast('success', t('success.notifiedStaff'), t('instruction.notifyEditedPartner'))
    const { editsection, ...updatedQuery } = route.query
    return router.push({ name: 'partnerInfo', query: updatedQuery })
  } catch (error) {
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    }
    displayMessage.value.isShown = true
  }
}

function handleCancel() {
  resetPartnerInfo()
  resetValidationState()
  displayMessage.value.isShown = false
  router.go(-1)
}

// --------------------------------------------------------
</script>
