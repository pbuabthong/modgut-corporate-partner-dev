<template>
  <div :key="route.fullPath">
    <Container :title="page.title" :icon="page.icon">
      <template #headerRight>
        <div class="tw-flex sm:tw-flex-row tw-flex-col tw-gap-3 tw-items-end sm:tw-items-center">
          <SwitchToggler
            v-if="route.name !== 'editProfile' && editableFields.includes('is_active')"
            @askConfirmation="updateStatus"
            v-model="data.is_active"
            :offLabel="ACCOUNT_STATUSES[0]"
            :onLabel="ACCOUNT_STATUSES[1]"
            :requiredConfirmation="isEditing"
            :disabled="!isEditing"
            class="sm:tw-order-first tw-order-last"
          />
          <Button
            v-if="hasRightToEdit"
            @click="handleGoToEdit"
            :label="t('action.editProfile')"
            icon="fa-solid fa-pen-to-square"
            buttonType="rightSlash"
            rounded
            class="c-btn-pri"
          />
        </div>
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
            :groupOptions="field.groupOptions"
            :isI18n="field.isI18n"
            :showFilter="field.showFilter"
            :required="field.required"
            :label="t(field.label)"
            :helpText="field.helpText"
            v-model="data[field.dataKey]"
            :readOnly="!isEditing"
            :disabled="checkDisabledField(field.dataKey, field)"
            v-model:invalid="validationState[field.dataKey].state"
            v-model:errorMessage="validationState[field.dataKey].message"
          />
        </div>
      </div>
      <div class="tw-grid tw-grid-cols-2 tw-gap-6">
        <MaximumAccounts
          v-if="isEditing"
          :maximumAccounts="maximumAccounts"
          :availableAccounts="availableAccounts"
          :affiliateName="affiliateName"
          class="tw-mt-6"
        />
        <RolePermissions :roles="data.roles" :class="{ 'tw-col-span-2': !isEditing }" />
      </div>
      <div v-if="isEditing" class="tw-flex tw-items-center tw-justify-end tw-gap-3 tw-mt-7">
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
          :isLoading="isLoading"
          :disabled="!isDirty || isLoading"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </div>
    </Container>
    <ConfirmUpdateStatusDialog
      ref="confirmUpdateStatusDialog"
      :account="data"
      @confirm="confirmUpdateStatus"
    />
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
          >
          </Button>
        </div>
      </template>
    </Dialog>
  </div>
</template>
<script lang="ts" setup>
import { computed, reactive, ref, watch } from 'vue'

import InputBox from '@/components/InputBox.vue'
import Button from '@/components/Button.vue'
import Container from '@/components/Container.vue'
import Message from 'primevue/message'
import Dialog from '@/components/Dialog.vue'
import SwitchToggler from '@/components/SwitchToggler.vue'
import MaximumAccounts from '@/views/account-form/components/MaximumAccounts.vue'
import RolePermissions from '@/views/account-form/components/RolePermissions.vue'
import ConfirmUpdateStatusDialog from './components/ConfirmUpdateStatusDialog.vue'

import { IAccount, IAccountProfile, IMaximumAccounts } from '@/types/data'
import { scrollToTop } from '@/utils/screen'
import { getCSRFConfig, hasHigherRole } from '@/utils/auth'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRoute, useRouter } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useToast } from '@/composables/toast'
const { showToast } = useToast()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

// Page ----------------------------------------------------------

import { accountAuthStore } from '@/stores/auth'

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

// Check if user has right to edit profile or other staff's account
const hasRightToEdit = computed(() => {
  const permissionKey = route.name === 'profile' ? 'edit_profile' : 'edit_staff_account'
  const hasPermission = accountAuthStore.permissions.includes(permissionKey)
  const isHigherRole = route.name === 'account' ? hasHigherRole(data) : true
  return !isEditing.value && hasPermission && isHigherRole
})

// ---------------------------------------------------------------

// Form ----------------------------------------------------------

import {
  ACCOUNT_PROFILE_INIT_STATE,
  ACCOUNT_STATUSES,
  AFFILIATE_ROLES,
  PARTNER_ROLES,
} from '@/defaults/account'

import { useProfileForm } from './composables/form'
const { fields, hasAffiliate, roles, EDITABLE_FIELD } = useProfileForm()

const data = reactive<IAccountProfile>({ ...ACCOUNT_PROFILE_INIT_STATE })
const dataBeforeChange = ref<IAccountProfile>({ ...ACCOUNT_PROFILE_INIT_STATE })

// Successful Modal
const successful = ref(false)
const successMessage = ref<string>('')

const editableFields = computed(() => {
  // Check if user has right to edit profile or other staff's account
  const editingType = route.name === 'editProfile' ? 'self' : 'other'
  const systemRoles = getSystemRoles(accountAuthStore)
  const hasPartnerRole = systemRoles.some((role) => PARTNER_ROLES.includes(role))
  const hasAffiliateRole = systemRoles.some((role) => AFFILIATE_ROLES.includes(role))
  const hasBothRole = hasPartnerRole && hasAffiliateRole
  const currentEditableFields = new Set()
  systemRoles.forEach((sr) => {
    const editableFields = EDITABLE_FIELD[sr as keyof typeof EDITABLE_FIELD][editingType]
    // * If it's a partner role, add it!
    // * If user not have both role type, add it!
    // * If has both role type, will add affiliate role's permission if matched affiliate
    if (
      PARTNER_ROLES.includes(sr) ||
      !hasBothRole ||
      (hasBothRole &&
        AFFILIATE_ROLES.includes(sr) &&
        data.affiliate === accountAuthStore.affiliate.id)
    ) {
      editableFields.forEach((ef) => currentEditableFields.add(ef))
    }
  })
  return [...currentEditableFields.values()] as string[]
})

// Update `hasAffiliate` when `data.affiliate` is changed, for dynamic role choices
watch(
  () => data.affiliate,
  () => (hasAffiliate.value = !!data.affiliate)
)

// Watch role change, undo if try to add same system_role
watch(
  () => data.roles,
  (newVal, oldVal) => {
    const systemRoleList = newVal.map((role) => role.system_role)
    const systemRoleSet = new Set(systemRoleList)
    if (systemRoleList.length === systemRoleSet.size) return
    data.roles = oldVal
  }
)

// Check if field is disabled
function checkDisabledField(_: string, field: IFormConfig) {
  // If field is disabled or not in editing mode, just disable it
  if (field.disabled || !isEditing.value) return true
  // If field is in editableFields, enable it
  if (editableFields.value.includes(field.dataKey as string)) return false
  return true
}

// ---------------------------------------------------------------

// Staff Data ----------------------------------------------------

import axios, { AxiosError } from 'axios'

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
      roles: resultData.roles,
      is_active: resultData.is_active,
    } as IAccountProfile)
    // Set system role in `userProfileForm`
    roles.value = resultData.roles
    // Set data before change
    dataBeforeChange.value = { ...data }
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    } else if (error instanceof Error) {
      displayMessage.value.message = error.message
    } else {
      displayMessage.value.message = t('error.unknown')
    }
    displayMessage.value.isShown = true
  }
}
getSpecificStaff()

// ---------------------------------------------------------------

// Maximum Accounts -----------------------------------------------------

import { getSystemRoles } from '@/utils/profile'

import { useAccount } from '@/composables/account'
const { getRoleMaximumAccounts } = useAccount()

import { useAffiliate } from '@/composables/affiliate'
const { getAffiliateInfo } = useAffiliate()

const maximumAccounts = ref<IMaximumAccounts>({})
const initialAvailableAccounts = ref<IMaximumAccounts>({})

async function init() {
  const maximumAvailableAccounts = await getRoleMaximumAccounts()
  maximumAccounts.value = maximumAvailableAccounts.role_limits
  initialAvailableAccounts.value = maximumAvailableAccounts.role_availables
}
init()

const affiliateName = ref('')
watch(
  () => data.affiliate,
  async (affiliate) => {
    if (!affiliate) return
    // Get affiliate name
    const affiliateInfo = await getAffiliateInfo(affiliate)
    affiliateName.value = affiliateInfo
      ? t('template', {
          th: affiliateInfo.name_th,
          en: affiliateInfo.name_en,
        })
      : ''
    // Get maximum account of each role for affiliate
    const maximumAvailableAccounts = await getRoleMaximumAccounts(affiliate)
    maximumAccounts.value = maximumAvailableAccounts.role_limits
    initialAvailableAccounts.value = maximumAvailableAccounts.role_availables
  }
)

const availableAccounts = computed(() => {

  const available = { ...initialAvailableAccounts.value }
  
  // Do not remove current staff's role from available if staff is inactive
  if (!data.is_active) return available

  // Get system roles before change
  // If staff is changed from inactive to active, Do not count roles before change
  const isChangedToActive = dataBeforeChange.value.is_active !== data.is_active && data.is_active
  const systemRolesBeforeChanged = isChangedToActive ? [] : getSystemRoles(dataBeforeChange.value)
  
  // Remove current staff's role from available
  systemRolesBeforeChanged.forEach((role) => {
    const count = available[role as keyof IMaximumAccounts] || 0
    const isSameAffiliate = data.affiliate === dataBeforeChange.value.affiliate
    const isPartnerRole = PARTNER_ROLES.includes(role)
    const needRoleRemoval = isPartnerRole || isSameAffiliate
    available[role as keyof IMaximumAccounts] = count + (needRoleRemoval ? 1 : 0)
  })
  const selectedSystemRoles = getSystemRoles(data)
  Object.entries(available).forEach(([role, max]) => {
    const count = selectedSystemRoles.filter((r) => r === role).length
    available[role as keyof IMaximumAccounts] = max - count
  })
  return available
})

// ---------------------------------------------------------------

// Save changes -----------------------------------------------------

import { ValidationError } from 'joi'
import { validateAccountProfile } from '@/views/account-form/validators/account'

const validationError = ref<ValidationError>()

// Maximum Accounts without couting current staff's roles
const maximumAccountsForValidation = computed(() => {
  const available = { ...initialAvailableAccounts.value }
  const systemRoles = getSystemRoles(data)

  // If staff is changed from inactive to active, co not count roles before change
  const isChangedToActive = dataBeforeChange.value.is_active !== data.is_active && data.is_active
  const systemRolesBeforeChanged = isChangedToActive ? [] : getSystemRoles(dataBeforeChange.value)

  // If staff is inactive, add every role by 1 to prevent including role of current staff
  if (!data.is_active) {
    systemRoles.forEach((role) => {
      const count = available[role as keyof IMaximumAccounts] || 0
      available[role as keyof IMaximumAccounts] = count + 1
    })
    return available
  }

  // Otherwise, if it's partner role or same affiliate, add 1 to prevent including role of current staff
  systemRolesBeforeChanged.forEach((role) => {
    const count = available[role as keyof IMaximumAccounts] || 0
    const isPartnerRole = PARTNER_ROLES.includes(role)
    const isSameAffiliate = data.affiliate === dataBeforeChange.value.affiliate
    const needRoleRemoval = isPartnerRole || isSameAffiliate
    available[role as keyof IMaximumAccounts] = count + (needRoleRemoval ? 1 : 0)
  })
  return available
})

// Submit & Validation
function submit() {
  validationError.value = undefined
  try {
    // Validation
    const validation = validateAccountProfile(data, maximumAccountsForValidation.value)
    if (validation.error) throw validation.error
    displayMessage.value.isShown = false
    saveSpecificStaff(staffId.value)
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof ValidationError) {
      validationError.value = error
      scrollToTop()
      displayMessage.value.message = t('error.invalidStaffProfile', {
        info: t('instruction.checkFormValidity'),
      })
    } else {
      displayMessage.value.message = t('error.unknown')
    }
    displayMessage.value.isShown = true
  }
}

async function saveSpecificStaff(staff_id: string) {
  try {
    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Send request
    const body = {
      staff_id: staff_id,
      first_name: data.first_name,
      last_name: data.last_name,
      middle_name: data.middle_name,
      affiliate_id: data.affiliate,
      roles: data.roles,
      email: data.email,
      inter_call_code: data.inter_call_code,
      account_mobile: data.account_mobile,
      is_active: data.is_active,
    }
    const result = await axios.put(`/api/staff_account/info`, body, getCSRFConfig())
    successful.value = true
    successMessage.value = t('success.editStaffAccount')

    // Show toast message
    if (!result.data.notified) return
    showToast('success', t('success.notifiedStaff'), t('instruction.notifyEditedAccount'))
  } catch (error) {
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    }
    displayMessage.value.isShown = true
  } finally {
    setLoading(false)
  }
}

// ---------------------------------------------------------------

// Confirm update status -----------------------------------------

const confirmUpdateStatusDialog = ref()

// Open confirmation dialog
function updateStatus() {
  confirmUpdateStatusDialog.value.visible = true
}

// Update affiliate status and close the dialog
function confirmUpdateStatus() {
  data.is_active = !data.is_active
  confirmUpdateStatusDialog.value.visible = false
}

// ---------------------------------------------------------------

// Validation ----------------------------------------------------

import { getInvalidKeys, setFormValidationStates } from '@/utils/form'
import { IFormConfig, IFormValidationState } from '@/types/form'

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

// Handle unsave changes or nothing changes -----------------------------------------

import { isDiffer } from '@/utils/form'
import { useDirty } from '@/composables/dirty'
const { setDirty, clearDirty, isDirty } = useDirty()

watch(data, () => {
  if (isEditing.value && isDiffer(dataBeforeChange.value, data)) setDirty()
})

function handleSuccessfulLeave() {
  clearDirty()
  if (route.params.id) router.push({ name: 'account', params: { id: route.params.id } })
  else router.push({ name: 'profile' })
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
</script>
