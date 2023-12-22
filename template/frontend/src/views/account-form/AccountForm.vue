<template>
  <div>
    <Container :title="t('action.addAccount')" icon="fa-solid fa-user" type="2Columns">
      <template #top>
        <Message
          v-if="displayMessage.isShown"
          :severity="displayMessage.severity"
          :closable="false"
          class="tw-mb-6"
        >
          {{ displayMessage.message }}
        </Message>
      </template>
      <template #left>
        <InlineDisplay
          v-if="route.query.affiliate"
          :title="t('title.affiliateName')"
          size="lg"
          class="tw-mb-6"
        >
          {{ currentAffiliate }}
        </InlineDisplay>
        <InlineDisplay :title="t('title.accountNumber')" size="lg" class="tw-mb-6">
          {{ amount }}
          <span v-if="additional" class="tw-text-slate-500 tw-ml-1">(+{{ additional }})</span>
        </InlineDisplay>
        <DataTable
          :data="accounts"
          :frozenData="newAccountsDT"
          :headers="headers.addTable"
          size="sm"
          sortField="role"
          paginator
          noorder
          :isLoading="isLoading"
        >
          <template #col(account_mobile)="slotProps">
            <div v-if="slotProps.datatable.data.inter_call_code">
              ({{ slotProps.datatable.data.inter_call_code }})
            </div>
            <div>{{ slotProps.datatable.data.account_mobile }}</div>
          </template>
          <template #col(role)="slotProps">
            <RichCell>
              <template #title>{{ slotProps.datatable.data.roles[0].display_role }}</template>
              <template #subtitle>{{ slotProps.datatable.data.roles[0].system_role }}</template>
            </RichCell>
          </template>
          <template #col(is_active)="slotProps">
            <div
              :class="getStatusClasses(slotProps.datatable.data.is_active)?.color"
              class="tw-flex tw-items-center tw-capitalize"
            >
              <i
                :class="getStatusClasses(slotProps.datatable.data.is_active)?.icon"
                class="fa-solid tw-mr-1"
              ></i>
              <span>{{ slotProps.datatable.data.is_active ? 'Active' : 'Inactive' }}</span>
            </div>
          </template>
          <template #action="slotProps">
            <div v-if="slotProps.datatable.frozenRow" class="tw-flex tw-items-center tw-gap-1">
              <button
                @click="editAccount(slotProps.datatable.data)"
                class="c-btn-slate c-btn-square tw-rounded-lg tw-shadow"
              >
                <i class="fa-regular fa-edit"></i>
              </button>
              <button
                @click="removeNewAccount(slotProps.datatable.data.id)"
                class="c-btn-rose c-btn-square tw-rounded-lg tw-shadow"
              >
                <i class="fa-regular fa-trash-alt"></i>
              </button>
            </div>
          </template>
        </DataTable>
        <MaximumAccounts
          :maximumAccounts="maximumAccounts"
          :availableAccounts="availableAccounts"
        />
      </template>
      <template #right>
        <div class="sm:tw-w-5/6 tw-w-11/12 tw-mx-auto">
          <div class="tw-w-full tw-flex tw-items-center tw-justify-end tw-gap-1 tw-mb-8">
            <div class="tw-font-medium">{{ t('title.status') }} :</div>
            <SwitchToggler
              v-model="data.is_active"
              :offLabel="ACCOUNT_STATUSES[0]"
              :onLabel="ACCOUNT_STATUSES[1]"
              class="tw-pl-2"
            />
          </div>
          <div class="tw-grid tw-grid-cols-6 tw-gap-3">
            <template v-for="(field, key) in fields">
              <InputBox
                v-model="data[field.dataKey]"
                :id="(key as string)"
                :label="t(field.label)"
                :type="field.type"
                :options="field.options"
                :groupOptions="field.groupOptions"
                :showFilter="field.showFilter"
                :required="field.required"
                :helpText="field.helpText"
                :disabled="isLoading || checkDisableField(field.dataKey)"
                v-model:invalid="validationState[field.dataKey].state"
                v-model:errorMessage="validationState[field.dataKey].message"
                :class="field.span"
                class="tw-w-full"
              />
            </template>
          </div>
          <div
            v-if="rolePermissions.length"
            class="tw-my-5 tw-bg-slate-50 tw-rounded-lg tw-align-middle tw-py-4 tw-px-8"
          >
            <div v-for="(permission, index) in rolePermissions">
              <li class="tw-text-slate-500" :class="{ 'tw-pt-1': index }">
                {{ t(permission.label) }}
                <b v-if="typeof permission.permission == 'string'">{{
                  t(permission.permission)
                }}</b>
              </li>
            </div>
          </div>
          <div class="tw-mt-6 tw-pt-6 tw-border-t">
            <Button
              @click="addAccount"
              :label="t('common.add')"
              icon="fa-solid fa-plus"
              class="c-btn-pri tw-p-1 tw-w-full"
            />
          </div>
        </div>
      </template>
      <template #bottom>
        <div class="tw-flex tw-items-center tw-justify-end tw-gap-3 tw-mt-12">
          <Button
            @click="router.push({ name: 'accounts' })"
            :label="t('common.cancel')"
            icon="fa-solid fa-xmark"
            buttonType="rightSlash"
            rounded
            class="c-btn-slate"
          />
          <Button
            @click="saveNewStaff"
            :label="t('common.save')"
            icon="fa-solid fa-floppy-disk"
            buttonType="rightSlash"
            rounded
            class="c-btn-pri"
            :disabled="isSaveLoading || !newAccountsDT.length"
          />
        </div>
      </template>
    </Container>
    <ConfirmEditDialog ref="confirmEditDialog" :account="accountToEdit" @confirm="confirmEditAccount" />
    <Dialog
      type="success"
      :visible="successful"
      :message="successMessage"
      @close="handleSuccessfulLeave"
      centered
      onlyClose
    />
  </div>
</template>
<script lang="ts" setup>
import { computed, reactive, ref, watch } from 'vue'
import axios, { AxiosError } from 'axios'

import InputBox from '@/components/InputBox.vue'
import Container from '@/components/Container.vue'
import InlineDisplay from '@/components/InlineDisplay.vue'
import DataTable from '@/components/DataTable.vue'
import RichCell from '@/components/RichCell.vue'
import Dialog from '@/components/Dialog.vue'
import SwitchToggler from '@/components/SwitchToggler.vue'
import Message from 'primevue/message'
import MaximumAccounts from './components/MaximumAccounts.vue'
import ConfirmEditDialog from './components/ConfirmEditDialog.vue'

import { IAffiliate, IAccount, IAccountDT, IMaximumAccounts, IRolePermission } from '@/types/data'
import { ACCOUNT_FORM_INIT_STATE, INITIAL_DISPLAY_STATE } from '@/assets/default'
import { ACCOUNT_STATUSES } from '@/defaults/account'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading()

// Form config ------------------------------------------------------------

import { getInvalidKeys, setFormValidationStates } from '@/utils/form'

import { useAccountForm } from './composables/form'
const { fields, AFFILIATE_OPTIONS } = useAccountForm()

// Data of the form
const data = reactive<IAccount>({ ...ACCOUNT_FORM_INIT_STATE })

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
function checkDisableField(dataKey: string) {
  switch (dataKey) {
    case 'affiliate':
      // If user is a Site Admin then disable affiliate field
      const isSiteAdmin = getSystemRoles(accountAuthStore).includes('Site Admin')
      // If affiliate is specified in query params
      const isAddToSpecificAffiliate = route.name === 'addAccount' && !!route.query.affiliate
      // If has added new account
      const hasAddedNewAccount = newAccounts.value.length > 0
      return isSiteAdmin || isAddToSpecificAffiliate || hasAddedNewAccount
    default:
      return false
  }
}

// ------------------------------------------------------------------------

// Affiliate --------------------------------------------------------------

import { useAffiliate } from '@/composables/affiliate'
const { getAffiliateInfo, getAffiliates, setAffiliateOptions } = useAffiliate()

const affiliates = ref<IAffiliate[]>([])
const currentAffiliate = ref<string>()

async function initCurrentAffiliate() {
  const affiliateId = route.query.affiliate as string
  if (!affiliateId) return undefined
  const result = await getAffiliateInfo(affiliateId)
  currentAffiliate.value = `${result.name} ${result.location ? `(${result.location})` : ''}`
  // lock value to specific affiliate
  const affiliate = affiliates.value.find((affiliate) => affiliate.id === route.query.affiliate)
  data.affiliate = AFFILIATE_OPTIONS.value.find(
    (option) => option.value.id === affiliate?.id
  )?.value
}

async function initAffiliates() {
  try {
    affiliates.value = await getAffiliates()
    setAffiliateOptions(affiliates.value)
    // Preselect affiliate if there is only one
    if (affiliates.value.length === 1) data.affiliate = AFFILIATE_OPTIONS.value[0].value
  } catch (error) {
    // TODO: Handle error
    console.error(error)
  }
}

// ------------------------------------------------------------------------

// Data of the table ------------------------------------------------------

import headers from './configs/headers.json'

import { useAccount } from '@/composables/account'
const { getAccountList, insertAccountDT, getRoleMaximumAccounts } = useAccount()

const maximumAccounts = ref<IMaximumAccounts>({})
const initialAvailableAccounts = ref<IMaximumAccounts>({})
const accounts = ref<IAccountDT[]>([])
const newAccounts = ref<IAccount[]>([])
const amount = computed(() => accounts.value.length)
const additional = computed(() => newAccounts.value.length)

async function initAccounts() {
  const affiliateId = route.query.affiliate as string
  const result = await getAccountList(50, affiliateId)
  accounts.value = insertAccountDT(result)
  // Get maximum account of each role for partner and affiliate (if specified)
  const maximumAvailableAccounts = await getRoleMaximumAccounts()
  maximumAccounts.value = maximumAvailableAccounts.role_limits
  initialAvailableAccounts.value = maximumAvailableAccounts.role_availables
}

// Remove new account from the table (unsave)
function removeNewAccount(id: string) {
  const index = newAccounts.value.findIndex((account) => account.id === id)
  newAccounts.value.splice(index, 1)
}

watch(
  () => data.affiliate,
  async (affiliate) => {
    if (!affiliate?.id) return
    // Filter accounts by affiliate
    const result = await getAccountList(50, affiliate.id)
    accounts.value = insertAccountDT(result)
    // Get maximum account of each role for affiliate
    const maximumAvailableAccounts = await getRoleMaximumAccounts(affiliate.id)
    console.log(maximumAvailableAccounts)
    maximumAccounts.value = maximumAvailableAccounts.role_limits
    initialAvailableAccounts.value = maximumAvailableAccounts.role_availables
  }
)

// ------------------------------------------------------------------------

// Submit account ---------------------------------------------------------

import { getResponseErrorMessage } from '@/utils/error'
import { accountAuthStore } from '@/stores/auth'
import { getCSRFConfig } from '@/utils/auth'

const { isLoading: isSaveLoading, setLoading: setSaveLoading } = useLoading()
setSaveLoading(false)

const successMessage = ref<string>('')
const successful = ref(false)
const displayMessage = reactive({ ...INITIAL_DISPLAY_STATE })

const newAccountsDT = computed(() => insertAccountDT(newAccounts.value))

async function saveNewStaff() {
  // Prevent multiple click
  if (isSaveLoading.value) return
  setSaveLoading(true)
  displayMessage.isShown = false
  // Send save request
  try {
    // Validation for new accounts
    const validation = validateAccountBatch(newAccounts.value)
    if (validation.error) throw validation.error
    // Send request
    let newAccountsList = newAccounts.value.map((account) => ({
      id: account.id,
      first_name: account.first_name,
      middle_name: account.middle_name,
      last_name: account.last_name,
      email: account.email,
      inter_call_code: account.inter_call_code,
      account_mobile: account.account_mobile,
      roles: account.roles,
      is_active: account.is_active,
    }))
    if (newAccountsList.length > 0) {
      const body = { new_staffs: newAccountsList, affiliate_id: data.affiliate?.id }
      const result = await axios.post('/api/staff_account/info', body, getCSRFConfig())
      successful.value = true
      successMessage.value = t('success.addStaffAccount', { number: result.data.new_staff_length })
    }
  } catch (error) {
    displayMessage.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.message = e.isI18n ? t(e.message) : e.message
      if (e.info) displayMessage.message += ` (${e.info})`
    } else if (error instanceof ValidationError) {
      const e = error as ValidationError
      displayMessage.message = t(e.message)
    } else {
      console.error(error)
    }
    displayMessage.isShown = true
  } finally {
    setSaveLoading(false)
  }
}

// ------------------------------------------------------------------------

// Add new account -------------------------------------------------------

import { ValidationError } from 'joi'
import { validateAccount, validateAccountBatch } from './validators/account'
import { IFormValidationState } from '@/types/form'
import { getSystemRoles } from '@/utils/profile'

const dataKeys = Object.keys(ACCOUNT_FORM_INIT_STATE)
const validationState = reactive<IFormValidationState>(setFormValidationStates(dataKeys))

const availableAccounts = computed(() => {
  const available = { ...initialAvailableAccounts.value }
  Object.entries(available).forEach(([key, val]) => {
    const role = key as keyof IMaximumAccounts
    const amount = newAccounts.value.filter((account) =>
      getSystemRoles(account).includes(role)
    ).length
    available[role] = val - amount
  })
  return available
})

// Reset data of the form to initial state
function resetFormData() {
  Object.entries(ACCOUNT_FORM_INIT_STATE).forEach(([key, val]) => {
    if (key === 'affiliate') return
    data[key as keyof IAccount] = val as never
  })
  Object.keys(validationState).forEach((key) => {
    validationState[key as keyof IFormValidationState].state = false
    validationState[key as keyof IFormValidationState].message = ''
  })
}

// Add new affiliate to the table (unsave)
function addAccount() {
  try {
    // Validate
    const validation = validateAccount(data, availableAccounts.value)
    if (validation.error) throw validation.error
    // Generate temporary id
    data.id = `TEMP${-(newAccounts.value.length + 1)}`
    const dataInstance = JSON.parse(JSON.stringify(data)) as IAccount
    newAccounts.value.push(dataInstance)
    resetFormData()
  } catch (error) {
    if (error instanceof ValidationError) {
      const ve = error as ValidationError
      const invalidKeys = getInvalidKeys(ve)
      invalidKeys.forEach((k) => {
        validationState[k as string].state = true
        const message = ve.details.find((d) => d.context?.label === k)?.message
        validationState[k as string].message = message as string
      })
    } else {
      console.error(error)
    }
  }
}

// ------------------------------------------------------------------------

// Edit account -----------------------------------------------------------

const accountToEdit = ref<IAccountDT>()
const confirmEditDialog = ref()

function editAccount(account: IAccountDT) {
  accountToEdit.value = account
  confirmEditDialog.value.visible = true
}

function confirmEditAccount() {
  const id = accountToEdit.value?.id
  if (!id) return
  // Apply specific account to the form
  const account = newAccounts.value.find((account) => account.id === id)
  if (!account) return
  Object.entries(account).forEach(([key, val]) => {
    data[key as keyof IAccount] = val as never
  })
  // Remove account from the table
  removeNewAccount(id)
}

// ------------------------------------------------------------------------

// Handle unsave changes --------------------------------------------------

import { useDirty } from '@/composables/dirty'
const { setDirty, clearDirty } = useDirty()

watch(data, () => setDirty())

// Handle leave on successful
function handleSuccessfulLeave() {
  clearDirty()
  router.push({ name: 'accounts' })
}

// ------------------------------------------------------------------------

// On created -------------------------------------------------------------

async function init() {
  await initAccounts()
  if (route.name === 'addAccount') await initAffiliates()
  if (route.query.affiliate) await initCurrentAffiliate()
  setLoading(false)
}
init()

// ------------------------------------------------------------------------

// Get Role Permissios ----------------------------------------------------
import { tableData } from '@/views/setting/configs/roleConfig'
const rolePermissions = ref<IRolePermission[]>([])
const allPermissions = JSON.parse(JSON.stringify(tableData))
allPermissions.shift()

watch(
  () => data.roles,
  () => {
    rolePermissions.value = allPermissions
      .map((permission: { [key: string]: any }) => {
        return { label: permission.label, permission: permission[data.roles[0]?.system_role] } // TODO: Display all roles' permissions
      })
      .filter((permission: IRolePermission) => permission.permission)
  }
)
// ------------------------------------------------------------------------

// Column 'Status' --------------------------------------------------------

function getStatusClasses(isActive: boolean) {
  if (isActive) return { color: 'tw-text-emerald-500', icon: 'fa-circle-check' }
  return { color: 'tw-text-rose-500', icon: 'fa-circle-xmark' }
}

// ------------------------------------------------------------------------
</script>
