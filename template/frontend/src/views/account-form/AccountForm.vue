<template>
  <div>
    <Container :title="t('action.addAccount')" icon="fa-solid fa-user" type="2Columns">
      <template #headerRight>
        <div v-if="!route.query.affiliate" class="tw-flex tw-items-center tw-gap-6">
          <SelectButton v-model="section" :options="sectionOptions" />
        </div>
      </template>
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
          :data="accountsByType"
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
              <template #title>{{ slotProps.datatable.data.role.display_role }}</template>
              <template #subtitle>{{ slotProps.datatable.data.role.system_role }}</template>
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
            <button
              v-if="slotProps.datatable.frozenRow"
              @click="removeNewAccount(slotProps.datatable.data.id)"
              class="c-btn-rose c-btn-square tw-rounded-lg tw-shadow"
            >
              <i class="fa-regular fa-trash-alt"></i>
            </button>
          </template>
        </DataTable>
        <div class="tw-mt-6 tw-text-slate-500">
          <div class="tw-font-medium tw-mb-1">
            {{ t('common.ps') }}: {{ t(`instruction.maximumAccounts.${route.query.section}`) }}
          </div>
          <div class="tw-grid tw-grid-cols-2 tw-gap-1">
            <div v-for="(max, role) in maximumAccounts">
              {{ role }}: {{ (max || 0) - (availableAccounts[role] || 0) }}/{{ max }}
              {{ t('unit.account') }}
            </div>
          </div>
        </div>
      </template>
      <template #right>
        <div class="sm:tw-w-5/6 tw-w-11/12 tw-mx-auto">
          <InputBox
            v-if="route.query.section === 'affiliate'"
            id="affiliate-dropdown"
            v-model="data.affiliate"
            :label="t('title.affiliate')"
            type="dropdown"
            :options="AFFILIATE_OPTIONS"
            :disabled="isLoading || checkDisableField('affiliate')"
            showFilter
            class="tw-w-full tw-mb-6 tw-pb-6 tw-border-b"
            v-tooltip.top="!data.affiliate ? t('instruction.selectAffiliate') : ''"
          />
          <template
            v-if="data.affiliate || route.query.affiliate || route.query.section === 'partner'"
          >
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
                  v-if="checkDisplayField(field.dataKey)"
                  v-model="data[field.dataKey]"
                  :id="(key as string)"
                  :label="t(field.label)"
                  :type="field.type"
                  :options="field.options"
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
          </template>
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
import Message from 'primevue/message'
import SelectButton from '@/components/SelectButton.vue'
import SwitchToggler from '@/components/SwitchToggler.vue'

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

// Page -------------------------------------------------------------------

import { useSection } from '@/composables/section'
const { section } = useSection('affiliate')

const sectionOptions = [
  { title: 'title.partner', value: 'partner' },
  { title: 'title.affiliate', value: 'affiliate' },
]

// ------------------------------------------------------------------------

// Form config ------------------------------------------------------------

import { getInvalidKeys, setFormValidationStates } from '@/utils/form'

import { useAccountForm } from './composables/form'
const { fields, hasAffiliate, AFFILIATE_OPTIONS } = useAccountForm()

// Data of the form
const data = reactive<IAccount>({ ...ACCOUNT_FORM_INIT_STATE })

// Check if field is displayed
function checkDisplayField(dataKey: string) {
  // If section is partner then hide affiliate field
  if (route.query.section === 'partner' && dataKey === 'affiliate') return false
  return true
}

// Check if field is disabled
function checkDisableField(dataKey: string) {
  switch (dataKey) {
    case 'affiliate':
      // If user is a Site Admin then disable affiliate field
      const isSiteAdmin = accountAuthStore.system_roles.includes('Site Admin')
      // If affiliate is specified in query params
      const isAddToSpecificAffiliate = route.name === 'addAccount' && !!route.query.affiliate
      // If has added new account
      const hasAddedNewAccount = newAccounts.value.length > 0
      return isSiteAdmin || isAddToSpecificAffiliate || hasAddedNewAccount
    default:
      return false
  }
}

// Update `hasAffiliate` when `data.affiliate` is changed, for dynamic role choices
watch(
  () => data.affiliate,
  () => (hasAffiliate.value = !!data.affiliate)
)

// ------------------------------------------------------------------------

// Affiliate --------------------------------------------------------------

import { PARTNER_ROLES } from '@/defaults/account'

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
const accounts = ref<IAccountDT[]>([])
const newAccounts = ref<IAccount[]>([])
const amount = computed(() => accountsByType.value.length)
const additional = computed(() => newAccounts.value.length)

// TODO: Remove this and change to 1 section
const accountsByType = computed<IAccountDT[]>(() => {
  // If section is partner then show only partner accounts
  if (route.query.section === 'partner')
    return accounts.value.filter((account) => PARTNER_ROLES.includes(account.roles.system_roles[0]))
  // If section is affiliate then show only affiliate accounts
  if (route.query.section === 'affiliate')
    return accounts.value.filter(
      (account) =>
        (!PARTNER_ROLES.includes(account.roles.system_roles[0]) && !data.affiliate?.name) ||
        (data.affiliate?.name && account.affiliate === data.affiliate?.name)
    )
  return accounts.value
})

async function initAccounts() {
  const affiliateId = route.query.affiliate as string
  const result = await getAccountList(50, affiliateId)
  accounts.value = insertAccountDT(result)
  // Get maximum account of each role for `partner` section or affiliate specified in query params
  if (route.query.section !== 'partner' && !affiliateId) return
  maximumAccounts.value = await getRoleMaximumAccounts()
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
    maximumAccounts.value = await getRoleMaximumAccounts(affiliate.id)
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
import { validateAccount } from './validators/account'
import { IFormValidationState } from '@/types/form'

const dataKeys = Object.keys(ACCOUNT_FORM_INIT_STATE)
const validationState = reactive<IFormValidationState>(setFormValidationStates(dataKeys))

const availableAccounts = computed(() => {
  const available = { ...maximumAccounts.value }
  Object.entries(available).forEach(([key, val]) => {
    const role = key as keyof IMaximumAccounts
    const amount = [...accountsByType.value, ...newAccounts.value].filter((account) =>
      account.roles.system_roles.includes(role)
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

// Handle unsave changes --------------------------------------------------

import { useDirty } from '@/composables/dirty'
const { setDirty, clearDirty, cancelKey } = useDirty()

watch(data, () => setDirty())

// On cancel leave, reset section to initial state
watch(cancelKey, () => (section.value = route.query.section as string))

watch(
  () => route.query.section,
  async (section) => {
    rolePermissions.value = []
    // Reset data of the form to initial state
    Object.assign(data, { ...ACCOUNT_FORM_INIT_STATE })
    newAccounts.value = []
    Object.assign(validationState, setFormValidationStates(dataKeys))
    // Reset display message
    Object.assign(displayMessage, { ...INITIAL_DISPLAY_STATE })
    // Reset maximum accounts
    if (section === 'partner') maximumAccounts.value = await getRoleMaximumAccounts()
    else maximumAccounts.value = {}
  }
)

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

// Get Role Permissios -------------------------------------------------------------
import { tableData } from '@/views/setting/configs/roleConfig'
const rolePermissions = ref<IRolePermission[]>([])
const allPermissions = JSON.parse(JSON.stringify(tableData))
allPermissions.shift()

watch(
  () => data.roles,
  () => {
    rolePermissions.value = allPermissions
      .map((permission: { [key: string]: any }) => {
        return { label: permission.label, permission: permission[data.roles.system_roles[0]] } // TODO: Display all roles' permissions
      })
      .filter((permission: IRolePermission) => permission.permission)
  }
)
// ------------------------------------------------------------------------

// Column 'Status' -------------------------
function getStatusClasses(isActive: boolean) {
  if (isActive) return { color: 'tw-text-emerald-500', icon: 'fa-circle-check' }
  return { color: 'tw-text-rose-500', icon: 'fa-circle-xmark' }
}
// -----------------------------------------
</script>
