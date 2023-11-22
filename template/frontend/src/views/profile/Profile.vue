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
      <Message v-if="displayMessage.isShown" :severity="displayMessage.severity" :closable="false">
        {{ displayMessage.message }}
      </Message>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <div v-for="(field, key) in fields" :class="field.span">
          <InputBox
            :id="(key as string)"
            :type="field.type"
            :options="field.options"
            :showFilter="field.showFilter"
            :required="field.required"
            :label="t(field.label)"
            :helpText="field.helpText"
            v-model="data[field.dataKey]"
            :disabled="field.disabled || !isEditing"
            v-model:invalid="validationState[field.dataKey].state"
            v-model:errorMessage="validationState[field.dataKey].message"
          />
        </div>
      </div>
      <div
        v-if="rolePermissions.length"
        class="tw-my-5 tw-bg-slate-50 tw-rounded-lg tw-align-middle tw-py-4 tw-px-8"
      >
        <div v-for="(permission, index) in rolePermissions">
          <li class="tw-text-slate-500" :class="{ 'tw-pt-1': index }">
            {{ t(permission.label) }}
            <b v-if="typeof permission.permission == 'string'">{{ t(permission.permission) }}</b>
          </li>
        </div>
      </div>
      <div v-if="isEditing" class="tw-flex tw-items-center tw-justify-end tw-gap-3 tw-mt-7">
        <Button
          @click="deActiveAccount"
          label="Deactive"
          icon="fa-solid fa-xmark"
          buttonType="rightSlash"
          rounded
          class="c-btn-slate tw-bg-red-300"
        />
        <Button
          @click="handleGoingBack"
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
    <Dialog v-model:visible="successful" type="success">
      <div class="tw-text-center">
        <div>{{ successMessage }}</div>
      </div>
      <template #action>
        <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
          <Button
            @click="handleSuccessfulLeave"
            :label="t('common.close')"
            icon="fa-solid fa-xmark"
            rounded
            buttonType="rightSlash"
            class="c-btn-slate"
          />
        </div>
      </template>
    </Dialog>
  </div>
</template>
<script lang="ts" setup>
import { computed, reactive, ref, watch } from 'vue'

import Button from '@/components/Button.vue'
import Container from '@/components/Container.vue'
import Message from 'primevue/message'
import Dialog from '@/components/Dialog.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRoute, useRouter } from 'vue-router'
const router = useRouter()
const route = useRoute()

// Page ----------------------------------------------------------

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

// Profile Editing
const EDITING_ROUTES = ['editProfile', 'editAccount']
const isEditing = computed(() => EDITING_ROUTES.includes(route.name as string))

// ---------------------------------------------------------------

// Form ----------------------------------------------------------

import { IAccount, IAccountProfile, IMaximumAccounts, IRolePermission } from '@/types/data'
import { ACCOUNT_PROFILE_INIT_STATE, INITIAL_DISPLAY_STATE } from '@/assets/default'

import { useProfileForm } from './composables/form'
const { fields, hasAffiliate, role } = useProfileForm()

const data = reactive<IAccountProfile>({ ...ACCOUNT_PROFILE_INIT_STATE })

// Update `hasAffiliate` when `data.affiliate` is changed, for dynamic role choices
watch(
  () => data.affiliate,
  () => (hasAffiliate.value = !!data.affiliate)
)

// Successful Modal
const successful = ref(false)
const successMessage = ref<string>('')

// ---------------------------------------------------------------

// Staff Data ----------------------------------------------------

import axios, { AxiosError } from 'axios'
import { accountAuthStore } from '@/stores/auth'

const staffId = ref<string>(route.params.id as string)

async function getSpecificStaff() {
  try {
    const params = {
      params: { staff_id: staffId.value || accountAuthStore.id },
    }
    const result = await axios.get('/api/staff_account/info', params)
    const resultData = result.data as IAccount
    Object.assign(data, {
      id: resultData.id,
      first_name: resultData.first_name,
      middle_name: resultData.middle_name,
      last_name: resultData.last_name,
      email: resultData.email,
      inter_call_code: resultData.inter_call_code,
      account_mobile: resultData.account_mobile,
      affiliate: resultData.affiliate?.id,
      role: resultData.role,
    } as IAccountProfile)
    // Set system role in `userProfileForm`
    role.value = resultData.role
  } catch (error) {
    // TODO: Handle error
    console.error(error)
  }
}
getSpecificStaff()

// ---------------------------------------------------------------

// Maximum Accounts -----------------------------------------------------

import { useAccount } from '@/composables/account'
const { getRoleMaximumAccounts } = useAccount()
const maximumAccounts = ref<IMaximumAccounts>({})

async function init() {
  maximumAccounts.value = await getRoleMaximumAccounts()
}
init()

watch(
  () => data.affiliate,
  async (affiliate) => {
    if (!affiliate) return
    maximumAccounts.value = await getRoleMaximumAccounts(affiliate)
  }
)

// ---------------------------------------------------------------

// Save changes -----------------------------------------------------

import { ValidationError } from 'joi'
import { validateAccountProfile } from '@/views/account-form/validators/account'
import { scrollToTop } from '@/utils/screen'
import { getCSRFConfig } from '@/utils/auth'
import { getResponseErrorMessage } from '@/utils/error'

const validationError = ref<ValidationError>()
const displayMessage = reactive({ ...INITIAL_DISPLAY_STATE })

// Submit & Validation
function submit() {
  validationError.value = undefined
  try {
    const validation = validateAccountProfile(data, maximumAccounts.value)
    if (validation.error) throw validation.error
    displayMessage.isShown = false
    saveSpecificStaff(staffId.value)
  } catch (error) {
    displayMessage.severity = 'error'
    if (error instanceof ValidationError) {
      validationError.value = error
      scrollToTop()
      displayMessage.message = t('error.invalidStaffProfile')
    } else {
      //TODO: better handle
      console.error(error)
    }
    displayMessage.isShown = true
  }
}

async function saveSpecificStaff(staff_id: string) {
  try {
    const body = {
      staff_id: staff_id,
      first_name: data.first_name,
      last_name: data.last_name,
      middle_name: data.middle_name,
      affiliate_id: data.affiliate,
      role: data.role,
      email: data.email,
      inter_call_code: data.inter_call_code,
      account_mobile: data.account_mobile,
    }
    await axios.put(`/api/staff_account/info`, body, getCSRFConfig())
    successful.value = true
    successMessage.value = t('success.editStaffAccount')
  } catch (error) {
    displayMessage.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.message = e.isI18n ? t(e.message) : e.message
    }
    displayMessage.isShown = true
  }
}

// ---------------------------------------------------------------

// Validation ----------------------------------------------------

import { getInvalidKeys, setFormValidationStates } from '@/utils/form'
import { IFormValidationState } from '@/types/form'

const dataKeys = Object.keys(ACCOUNT_PROFILE_INIT_STATE)
const validationState = reactive<IFormValidationState>(setFormValidationStates(dataKeys))

watch(validationError, (ve: ValidationError | undefined) => {
  if (!ve) return
  const invalidKeys = getInvalidKeys(ve)
  invalidKeys.forEach((k) => {
    validationState[k as string].state = true
    const message = ve.details.find((d) => d.context?.label === k)?.message
    validationState[k as string].message = message as string
  })
})

// ---------------------------------------------------------------

// Handle unsave changes -----------------------------------------

import { useDirty } from '@/composables/dirty'
const { setDirty, clearDirty } = useDirty()

watch(data, () => isEditing.value && setDirty())

function handleSuccessfulLeave() {
  clearDirty()
  router.push({ name: 'account', params: { id: route.params.id } })
}

// ---------------------------------------------------------------

// Router --------------------------------------------------------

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

// ---------------------------------------------------------------

// Deactive Account ------------------------------------------------
async function deActiveAccount() {
  try {
    const body = {
      staff_id: staffId.value,
    }
    await axios.delete(`/api/staff_account/info`, { data: body, ...getCSRFConfig() })  
    console.log('deactive')
  } catch (error) {
    //TODO: Handle error
    console.error(error)
  }
}
// ---------------------------------------------------------------

// Get Role Permissios -------------------------------------------------------------
import { tableData } from '@/views/setting/configs/roleConfig'
const rolePermissions = ref<IRolePermission[]>([])
const allPermissions = JSON.parse(JSON.stringify(tableData))
allPermissions.shift()

watch(
  () => data.role,
  () => {
    rolePermissions.value = allPermissions
      .map((permission: { [key: string]: any }) => {
        return { label: permission.label, permission: permission[data.role.system_role] }
      })
      .filter((permission: IRolePermission) => permission.permission)
  }
)
// ------------------------------------------------------------------------
</script>
