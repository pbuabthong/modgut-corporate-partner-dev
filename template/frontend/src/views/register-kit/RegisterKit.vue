<template>
  <div>
    <Header :title="t('title.kitRegister')" icon="fa-solid fa-vial" class="tw-mb-6" />
    <div class="tw-grid tw-grid-cols-12 tw-gap-3 tw-items-center">
      <InputBox
        id="test_kit_code"
        v-model="formData.test_kit_code"
        :label="t('title.kitCode')"
        required
        :disabled="isChecking"
        class="tw-col-span-6"
      />
      <InputBox
        id="lab_number"
        v-model="formData.lab_number"
        :label="t('title.labNumber')"
        required
        class="tw-col-span-6"
      />
      <div class="tw-col-span-6">
        <div class="tw-text-slate-500 tw-mb-1">{{ t('title.kitPackage') }}</div>
        <div>{{ kit.package || '—' }}</div>
      </div>
      <InputBox
        id="doctor_partner_id"
        v-model="formData.doctor_partner_id"
        :label="t('title.kitDoctorPartner')"
        type="dropdown"
        :options="doctors"
        showFilter
        required
        class="tw-col-span-6"
      />
      <div class="tw-col-span-5">
        <div class="tw-text-slate-500 tw-mb-1">{{ t('title.kitRegisterableAccountType') }}</div>
        <div>{{ kit.accountType || '—' }}</div>
      </div>
      <div class="tw-text-right tw-text-slate-500">{{ t('title.kitCustomer') }}:</div>
      <div class="tw-col-span-6">Foo Bar</div>
    </div>
    <div class="tw-flex tw-justify-between tw-items-center tw-mt-6">
      <Button
        @click="router.go(-1)"
        buttonType="leftSlash"
        :label="t('common.previous')"
        icon="fa-solid fa-caret-left"
        rounded
        class="c-btn-slate"
      />
      <Button
        buttonType="rightSlash"
        :label="t('common.submit')"
        icon="fa-solid fa-caret-right"
        rounded
        :disabled="true"
        class="c-btn-pri"
      />
    </div>
  </div>
</template>
<script lang="ts" setup>
import { reactive, ref, watch } from 'vue'
import { IDropdownOption } from '@/types'

import Header from '@/components/Header.vue'
import InputBox from '@/components/InputBox.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import { KIT_REGISTRATION_INITIATE_STATE } from '@/assets/default'
const formData = reactive({ ...KIT_REGISTRATION_INITIATE_STATE })

const KIT_INITIATE_STATE = { package: '', accountType: '' }
const kit = reactive({ ...KIT_INITIATE_STATE })
const doctors = ref<IDropdownOption[]>([])

import axios from 'axios'
// TODO: Get list of doctors

// Validate kit and show info -----------------------------------

import { validateTestKitCode } from '@/validators/kit'

const isChecking = ref(false)

watch(
  () => formData.test_kit_code,
  async (val) => {
    // Reset old kit info
    Object.assign(kit, { ...KIT_INITIATE_STATE })
    // Validate test kit code pattern, on valid, checkKit()
    const validation = validateTestKitCode(val)
    console.log(validation)
    if (validation.error) return
    await checkKit(val)
  }
)

async function checkKit(test_kit_code: string) {
  isChecking.value = true
  try {
    const params = { test_kit_code }
    const result = await axios.get('/api/kit/check', { params })
  } catch (error) {
  } finally {
    isChecking.value = false
  }
}

// –-------------------------------------------------------------
</script>
