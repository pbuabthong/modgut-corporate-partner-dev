<template>
  <div class="tw-relative">
    <div class="tw-flex tw-flex-row-reverse">
      <CurrentRegistrationInfo
        :useRegistrationPersist="Number(route.query.isRegisterExisting) === 1"
        linebreak
      />
    </div>
    <div class="tw-py-12">
      <div class="sm:tw-text-2xl tw-text-xl tw-font-medium tw-text-center tw-mb-12">
        <!-- withdraw -->
        <p v-if="route.query.isWithdraw">{{ t('instruction.chooseWithdrawConsentTypes') }}</p>

        <!-- given -->
        <p v-else>
          <!-- for existing customer -->
          <p v-if="isActive && !isPermission">กรุณาเลือกช่องทางในการส่งคำขอ<br>ลงทะเบียนบัญชีลูกค้ากับผู้ให้บริการรายใหม่</p>
          <p v-else-if="!isActive && !isPermission">กรุณาเลือกช่องทางในการส่งคำขอ<br>ลงทะเบียนบัญชีลูกค้ากับผู้ให้บริการรายใหม่ และเอกสารให้คำยินยอม</p>
          <!-- for new customer -->
          <p v-else-if="!isActive && isPermission">กรุณาเลือกช่องทางในการส่งเอกสารให้คำยินยอม</p>
        </p>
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
import { ref, onMounted } from 'vue'
import axios, { AxiosError } from 'axios'

import JumboButton from '@/components/JumboButton.vue'
import CurrentRegistrationInfo from '@/views/register/components/CurrentRegistrationInfo.vue'
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

const isActive = ref()
const isPermission = ref()

async function getActiveConsent() {
  try {
    const params = { user_id: route.query.cid }
    const result = await axios.get('/api/consent/is_active', { params })
    isActive.value = result.data.is_active
  } catch (error) {
    console.error(`Error getting active consent: ${error}`)
  }
}

async function getActivePermission() {
  try {
    const params = { user_id: route.query.cid }
    const result = await axios.get('/api/customer/is_permission', { params })
    isPermission.value = result.data.is_permission
  } catch (error) {
    console.error(`Error getting active consent: ${error}`)
  }
}

onMounted(() => {
  getActiveConsent()
  getActivePermission()
})
</script>
