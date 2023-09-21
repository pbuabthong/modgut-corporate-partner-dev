<template>
  <div :key="route.fullPath">
    <Container :title="page.title" :icon="page.icon">
      <template #headerRight>
        <Button
          v-if="!isEditing"
          @click="handleGoToEdit"
          :label="t('action.editProfile')"
          icon="fa-solid fa-pen-to-square"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </template>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <div v-for="(field, key) in fields" :class="field.span">
          <InputBox
            :id="(key as string)"
            :type="field.type"
            :options="field.options"
            :showFilter="field.showFilter"
            :required="field.required"
            :label="t(field.label)"
            v-model="data[field.dataKey]"
            :disabled="!isEditing"
          />
          <div v-if="isEditing">
            <div v-if="field.required">
              <span
                :id="`${field.dataKey}_warning`"
                :class="{
                  'tw-text-rose-500':
                    data[field.dataKey]?.trim() === null ||
                    data[field.dataKey]?.trim() === undefined ||
                    data[field.dataKey]?.trim() === '',
                  'd-none':
                    data[field.dataKey]?.trim() !== null &&
                    data[field.dataKey]?.trim() !== undefined &&
                    data[field.dataKey]?.trim() !== '',
                }"
                >กรุณาระบุข้อมูลนี้</span
              >
            </div>
          </div>
        </div>
      </div>
      <div v-if="isEditing" class="tw-flex tw-items-center tw-justify-end tw-gap-3 tw-mt-6">
        <Button
          @click="handleCancelChange"
          :label="t('common.cancel')"
          icon="fa-solid fa-xmark"
          buttonType="rightSlash"
          rounded
          class="c-btn-slate"
        />
        <Button
          @click="saveSpecificStaff(parseInt(route.params.id, 10))"
          :label="t('common.save')"
          icon="fa-solid fa-floppy-disk"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </div>
    </Container>
    <Modal v-model:visible="errorConfirming" type="error" noLabel="common.leave">
      <div class="tw-text-center">
        <div>กรุณาตรวจสอบข้อมูลอีกครั้ง</div>
        <span class="text-danger">{{ errorFromBackend }}</span>
      </div>
    </Modal>
    <Modal v-model:visible="confirming" type="success" noLabel="common.confirm">
      <div class="tw-text-center">
        <div>ยืนยันการแก้ไขข้อมูล</div>
      </div>
    </Modal>
    <UnsaveDialog v-model:visible="isShownUnsave" @leave="handleGoingBack" />
  </div>
</template>
<script lang="ts" setup>
import { computed, reactive, ref, watch } from 'vue'
import Button from '@/components/Button.vue'
import Container from '@/components/Container.vue'
import InputBox from '@/components/InputBox.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()
import axios from 'axios'

// Data
import { IAccountProfile, IAffiliate, IAffiliateIdentifier } from '@/types/data'
import { ACCOUNT_PROFILE_INITIATE_STATE, INITIAL_DISPLAY_STATE } from '@/assets/default'
const data = reactive<IAccountProfile>(ACCOUNT_PROFILE_INITIATE_STATE)

// Form config
import { config, setAffiliates } from './configs/formConfig'

const affiliates = ref<IAffiliate[]>([])
getAffiliateList()

const fields = reactive(config)
async function getAffiliateList() {
  try {
    const result = await axios({
      method: 'GET',
      url: `/api/affiliate/affiliate_list`,
    })
    affiliates.value = (result.data as IAffiliate[]).map((affiliate) => ({
      id: affiliate.id,
      name: affiliate.name,
      location: affiliate.location,
      type: affiliate.type,
      email: affiliate.email,
      status: affiliate.status,
    }))
    setAffiliates(affiliates.value as IAffiliateIdentifier[])
  } catch (error) {
    // TODO: Handle error
    console.log(`Error getting specific staff.`)
  }
}

// Profile Editing
import { useRoute, useRouter } from 'vue-router'
const router = useRouter()
const route = useRoute()
const EDITING_ROUTES = ['editProfile', 'editAccount']
const isEditing = computed(() => EDITING_ROUTES.includes(route.name as string))

// Confirmation Modal
const confirmSent = ref(false)
const confirming = ref(false)
const errorConfirming = ref(false)
const errorFromBackend = ref('')

let staff_id = parseInt(route.params.id, 10)
async function getSpecificStaff(staff_id: number) {
  try {
    const result = await axios({
      method: 'GET',
      url: `/api/staff_account/info`,
      params: { staff_id: staff_id },
    })
    Object.assign(data, {
      first_name: result.data.first_name,
      middle_name: result.data.middle_name,
      last_name: result.data.last_name,
      email: result.data.email,
      mobile: result.data.mobile,
      affiliate: result.data.affiliate?.name,
      location: result.data.affiliate?.location,
      role: result.data.role,
    })
  } catch (error) {
    // TODO: Handle error
    console.log(`Error getting specific staff.`)
  }
}
getSpecificStaff(staff_id)

async function saveSpecificStaff(staff_id: number) {
  try {
    const result = await axios({
      method: 'PUT',
      url: `/api/staff_account/info`,
      params: {
        staff_id: staff_id,
        first_name: data.first_name,
        last_name: data.last_name,
        middle_name: data.middle_name,
        affiliate: data.affiliate,
        location: data.location,
        role: data.role,
        email: data.email,
        mobile: data.mobile,
      },
    })
    confirmSent.value = true
    errorConfirming.value = false
    confirming.value = true
    errorFromBackend.value = ''

    console.log(result)
    setTimeout(() => router.push({ name: 'account', params: { id: route.params.id } }), 5000)
  } catch (error) {
    console.log(error.response.data.message)
    errorFromBackend.value = error.response.data.message
    confirmSent.value = false
    confirming.value = false
    errorConfirming.value = true
  }
}

// Handle unsave changes
import UnsaveDialog from '@/components/built-in/UnsaveDialog.vue'
import Modal from '@/components/Modal.vue'
import { isDirty, setDirty } from '@/utils/form'
const isShownUnsave = ref(false)
watch(fields, () => isEditing && !isDirty && setDirty(route))

// Handle cancle change
function handleCancelChange() {
  if (route.meta.isDirty) return (isShownUnsave.value = true)
  handleGoingBack()
}

function handleGoingBack() {
  switch (route.name) {
    case 'editProfile':
      return router.push({ name: 'profile' })
    case 'editAccount':
      return router.push({ name: 'account', params: { id: route.params.id } })
  }
}

function handleGoToEdit() {
  switch (route.name) {
    case 'profile':
      return router.push({ name: 'editProfile' })
    case 'account':
      return router.push({ name: 'editAccount', params: { id: route.params.id } })
  }
}

// Page Data
const page = computed(() => {
  switch (route.name) {
    case 'editProfile':
      return { title: t('action.editProfile'), icon: 'fa-solid fa-pen-to-square' }
    case 'account':
      return { title: t('title.account'), icon: 'fa-solid fa-address-card' }
    case 'editAccount':
      return { title: t('action.editAccount'), icon: 'fa-solid fa-pen-to-square' }
    case 'profile':
    default:
      return { title: t('title.myProfile'), icon: 'fa-solid fa-user' }
  }
})

// Get back and continue to do this
// Submit Form
// import { ValidationError } from 'joi'
// import { validateAccount } from '../accounts/validators/account'
// import { scrollToTop } from '@/utils/screen'
// const validationError = ref<ValidationError>()
// const displayMessage = reactive({ ...INITIAL_DISPLAY_STATE })
// function submit() {
//   validationError.value = undefined
//   try {
//     const validation = validateAccount(data)
//     if (validation.error) throw validation.error
//     router.push({ name: 'consentMethods' })
//   } catch (error) {
//     displayMessage.severity = 'error'
//     if (error instanceof ValidationError) {
//       validationError.value = error
//       scrollToTop()
//       displayMessage.message = t('error.invalidCustomerProfile')
//     } else {
//     }
//     displayMessage.isShown = true
//   }
// }
//
</script>
