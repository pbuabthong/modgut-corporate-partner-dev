<template>
  <div>
    <div class="tw-flex tw-items-center tw-justify-center tw-py-32">
      <div class="tw-text-center">
        <i
          class="fa-regular fa-circle-check fa-8x tw-text-emerald-500 tw-mb-6 tw-animate-bounce"
        ></i>
        <div class="tw-text-2xl tw-font-medium tw-mb-3">
          {{ t('success.customerAndKitRegistration') }}
        </div>
        <div class="tw-text-lg tw-mb-12 tw-text-emerald-500 tw-font-bold">
          {{ t('instruction.giveKitToCustomer') }}
        </div>
        <div class="tw-flex tw-items-center tw-justify-center tw-gap-3">
          <Button
            @click="handleSuccessfulLeave()"
            :label="t('common.leavePage')"
            icon="fa-solid fa-xmark"
            buttonType="leftSlash"
            size="large"
            rounded
            class="c-btn-slate"
          ></Button>
          <Button
            v-if="!disabledQuestionnaire"
            @click="
              router.push({ name: 'registerQuestionnaire', query: { htid: route.query.htid } })
            "
            :label="t('action.doQuestionnaire')"
            icon="fa-solid fa-chevron-right"
            buttonType="rightSlash"
            size="large"
            rounded
            class="c-btn-pri"
          ></Button>
        </div>
      </div>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import Button from '@/components/Button.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

// Check enable questionnaire ----------------------------

import axios from 'axios'

const disabledQuestionnaire = ref(true)

async function checkConfiguration() {
  try {
    const result = await axios.get('/api/partner/config')
    disabledQuestionnaire.value = !result.data.C1_is_lifestyle_questionnaire_required
  } catch (error) {
    console.error(error)
  }
}
checkConfiguration()

// -------------------------------------------------------

// Leave register kit procedure and clear registrationStore & persist

import { clearRegistrationStoreAndPersist } from '@/stores/kitRegistration'

function handleSuccessfulLeave() {
  clearRegistrationStoreAndPersist()
  router.push({ name: 'kits' })
}

// --------------------------------------------------------
</script>
