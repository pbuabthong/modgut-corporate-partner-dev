<template>
  <div :key="route.fullPath">
    <Container :title="page.title" :icon="page.icon">
      <template #headerRight>
        <Message
          v-if="displayMessage.isShown"
          :severity="displayMessage.severity"
          :closable="false"
        >
          {{ displayMessage.message }}
        </Message>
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
      <ProfileDetail editable v-model:data="data" :validationError="validationError" />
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
          @click="submit"
          :label="t('common.save')"
          icon="fa-solid fa-floppy-disk"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </div>
    </Container>
    <Dialog v-model:visible="confirming" type="success">
      <div class="tw-text-center">
        <div>{{ success_msg }}</div>
      </div>
      <template #action>
        <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
          <Button
            @click="
              route.meta.isDirty = false;
              router.push({ name: 'account', params: { id: route.params.id } })
            "
            :label="t('common.close')"
            icon="fa-solid fa-xmark"
            rounded
            buttonType="rightSlash"
            class="c-btn-slate"
          />
        </div>
      </template>
    </Dialog>
    <UnsaveDialog v-model:visible="isShownUnsave" @leave="handleGoingBack" />
  </div>
</template>
<script lang="ts" setup>
import ProfileDetail from '@/views/profile/components/ProfileDetail.vue'
import { computed, reactive, ref, watch } from 'vue'
import Button from '@/components/Button.vue'
import Container from '@/components/Container.vue'
import Message from 'primevue/message'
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
    console.log(`Error getting affiliates.`)
  }
}

// Profile Editing
import { useRoute, useRouter } from 'vue-router'
const router = useRouter()
const route = useRoute()
const EDITING_ROUTES = ['editProfile', 'editAccount']
const isEditing = computed(() => EDITING_ROUTES.includes(route.name as string))

// Confirmation Modal
const confirming = ref(false)
const success_msg = ref<string>('')
const staff_id = parseInt(route.params.id, 10)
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
    confirming.value = true
    success_msg.value = t('success.editStaffAccount')
  } catch (error) {
    console.log(error.response.data.message)
  }
}

// Handle unsave changes
import UnsaveDialog from '@/components/built-in/UnsaveDialog.vue'
import Dialog from '@/components/Dialog.vue'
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

// Validation + Submit Form
import { ValidationError } from 'joi'
import { validateAccountProfile } from '../accounts/validators/account'
import { scrollToTop } from '@/utils/screen'
const validationError = ref<ValidationError>()
const displayMessage = reactive({ ...INITIAL_DISPLAY_STATE })
function submit() {
  validationError.value = undefined
  try {
    const validation = validateAccountProfile(data)
    if (validation.error) throw validation.error
    displayMessage.isShown = false
    saveSpecificStaff(staff_id)
  } catch (error) {
    displayMessage.severity = 'error'
    if (error instanceof ValidationError) {
      validationError.value = error
      scrollToTop()
      displayMessage.message = t('error.invalidStaffProfile')
    } else {
    }
    displayMessage.isShown = true
  }
}
</script>
