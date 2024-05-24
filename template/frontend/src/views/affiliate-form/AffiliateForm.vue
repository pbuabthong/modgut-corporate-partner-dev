<template>
  <div>
    <Container
      showAsColOnMd
      :title="pageTitle"
      icon="fa-solid fa-building"
      type="2Columns"
      haveToggleHeader
    >
      <template #top>
        <Message
          v-if="displayMessage.isShown"
          :severity="displayMessage.severity"
          :closable="false"
        >
          {{ displayMessage.message }}
        </Message>
      </template>
      <template #left>
        <template v-if="route.name === 'addAffiliate'">
          <InlineDisplay :title="t('title.affiliateNumber')" class="tw-mb-6">
            {{ amount }}
            <span v-if="additional" class="tw-text-slate-500 tw-ml-1">(+{{ additional }})</span>
          </InlineDisplay>
          <DataTable
            :data="affiliates"
            :frozenData="newAffiliates"
            :headers="headers.addTable"
            size="sm"
            :rows="5"
            noorder
            :isLoading="isLoading"
          >
            <template #col(name_en)="slotProps">
              <RichCell>
                <template #title>
                  {{
                    t('template', {
                      th: slotProps.datatable.data.name_th,
                      en: slotProps.datatable.data.name_en,
                    })
                  }}
                </template>
                <template #subtitle>{{ slotProps.datatable.data.location }}</template>
              </RichCell>
            </template>
            <template #col(type)="slotProps">
              {{ t(`affiliateType.${slotProps.datatable.data.type}`) }}
            </template>
            <template #col(is_active)="slotProps">
              <div>
                <span
                  v-if="slotProps.datatable.data.is_active"
                  class="tw-flex tw-items-center tw-text-emerald-500"
                >
                  <i class="fa-solid fa-check-circle fa-lg tw-mr-2"></i>
                  Active
                </span>
                <span v-else class="tw-flex tw-items-center tw-text-rose-500">
                  <i class="fa-solid fa-xmark-circle fa-lg tw-mr-2"></i>
                  Inactive
                </span>
              </div>
            </template>
            <template #action="slotProps">
              <div v-if="slotProps.datatable.frozenRow" class="tw-flex tw-gap-2">
                <button
                  @click="editAddedAffiliate(slotProps.datatable.data)"
                  class="c-btn-slate c-btn-square tw-rounded-lg tw-shadow"
                >
                  <i class="fa-regular fa-edit"></i>
                </button>
                <button
                  @click="removeAddedAffiliate(slotProps.datatable.data)"
                  class="c-btn-rose c-btn-square tw-rounded-lg tw-shadow"
                >
                  <i class="fa-regular fa-trash-alt"></i>
                </button>
              </div>
            </template>
          </DataTable>
        </template>
        <template v-else-if="route.name === 'editAffiliate'">
          <TitleBox
            :title="t('title.dataBeforeChange')"
            backgroundClass="tw-bg-pri-900 tw-text-white"
            class="tw-mb-6"
          />
          <DataBeforeChange class="tw-w-full" :data="dataBeforeChange">
            <tr v-if="siteAdminBeforeChange.id">
              <td class="tw-text-slate-500 sm:tw-min-w-[6rem] tw-text-left">
                {{ t('title.siteAdmin') }}
              </td>
              <td class="tw-w-auto">
                <SiteAdminButton :data="siteAdminBeforeChange" />
              </td>
            </tr>
          </DataBeforeChange>
        </template>
      </template>
      <template #right>
        <div class="sm:tw-w-2/3 tw-w-11/12 tw-mx-auto xl:tw-mt-auto tw-mt-10">
          <div v-if="route.name === 'addAffiliate'" class="tw-border-b tw-mb-6 tw-pb-2">
            <div>{{ t('common.part') }} {{ isSiteAdminSection ? '2/2' : '1/2' }}</div>
            <div class="tw-flex 2xl:tw-flex-row lg:tw-flex-col tw-flex-row tw-gap-2 tw-mb-2">
              <Header
                :title="t(isSiteAdminSection ? 'action.addSiteAdmin' : 'title.affiliateInfo')"
              ></Header>
              <div class="2xl:tw-w-auto lg:tw-w-full tw-w-auto tw-ml-auto tw-mr-0">
                <Button
                  @click="isSelectExisting = !isSelectExisting"
                  v-if="isSiteAdminSection && !isSelectedExisting"
                  :label="t('action.selectExistingAccount')"
                  icon="fa-solid fa-user-tie"
                  class="c-btn-pri tw-p-1 tw-w-full"
                  size="large"
                />
                <Button
                  @click="unselectExisting()"
                  v-if="isSiteAdminSection && isSelectedExisting"
                  :label="t('action.unselect')"
                  icon="fa-solid fa-xmark"
                  class="c-btn-amber tw-p-1 tw-w-full"
                  size="large"
                />
              </div>
            </div>
          </div>
          <InputBox
            v-if="!isSiteAdminSection"
            v-for="(field, key) in affiliateForm"
            v-model="data[field.dataKey]"
            :id="key"
            :label="t(field.label)"
            :badge="field.badge"
            :type="field.type"
            :options="field.options"
            :isI18n="field.isI18n"
            :required="field.required"
            :helpText="field.helpText && t(field.helpText)"
            :caseConverter="field.caseConverter"
            class="tw-w-full tw-mb-6"
            v-model:invalid="validationState[field.dataKey].state"
            v-model:errorMessage="validationState[field.dataKey].message"
          />
          <div v-else class="tw-flex tw-flex-col">
            <template v-for="(field, key) in accountForm">
              <InputBox
                v-if="key === 'affiliate'"
                id="affiliate"
                :modelValue="t('template', { th: data.name_th || data.name_en, en: data.name_en })"
                :label="t('title.affiliate')"
                disabled
                class="tw-order-first tw-mb-6"
              />
              <InputBox
                v-else
                v-model="accountData[field.dataKey]"
                :id="(key as string)"
                :label="t(field.label)"
                :type="key === 'affiliate' ? 'text' : field.type"
                :options="field.options"
                :isI18n="field.isI18n"
                :groupOptions="field.groupOptions"
                :showFilter="field.showFilter"
                :required="field.required"
                :helpText="field.helpText"
                :disabled="isLoading || checkDisabledAccountFields(key as string)"
                v-model:invalid="accountValidationState[field.dataKey].state"
                v-model:errorMessage="accountValidationState[field.dataKey].message"
                :class="field.span"
                class="tw-w-full tw-mb-6"
              />
            </template>
          </div>
          <div v-if="route.name === 'addAffiliate'" class="tw-mt-6 tw-pt-6 tw-border-t">
            <Button
              @click="addAffiliate"
              v-if="!isSiteAdminSection"
              :label="t('action.addSiteAdmin')"
              icon="fa-solid fa-caret-right"
              class="c-btn-pri tw-p-1 tw-w-full"
            />
            <div v-else class="tw-flex tw-gap-3">
              <Button
                @click="isSiteAdminSection = false"
                :label="t('common.previous')"
                icon="fa-solid fa-caret-left"
                class="c-btn-slate tw-p-1 tw-w-7/12"
                buttonType="left"
              />
              <Button
                @click="addAffiliateWithAccount"
                :label="t('common.add')"
                icon="fa-solid fa-plus"
                class="c-btn-pri tw-p-1 tw-w-full"
              />
            </div>
          </div>
        </div>
      </template>
      <template #bottom>
        <div class="tw-flex tw-items-center tw-justify-end tw-gap-3 tw-mt-12">
          <Button
            @click="router.push({ name: 'affiliates' })"
            :label="t('common.cancel')"
            icon="fa-solid fa-xmark"
            buttonType="rightSlash"
            rounded
            class="c-btn-slate"
          />
          <div v-if="route.name === 'addAffiliate'">
            <Button
              @click="saveNewAffiliate"
              :label="t('common.save')"
              icon="fa-solid fa-floppy-disk"
              buttonType="rightSlash"
              rounded
              :disabled="isSaveLoading"
              class="c-btn-pri"
            />
          </div>
          <div v-if="route.name === 'editAffiliate'">
            <Button
              @click="submit"
              :label="t('common.save')"
              icon="fa-solid fa-floppy-disk"
              buttonType="rightSlash"
              rounded
              :disabled="isSaveLoading || !isDirty"
              class="c-btn-pri"
            />
          </div>
        </div>
        <NamingInstruction type="affiliate" class="tw-mt-12 tw-my-6" />
      </template>
      <template #headerRight>
        <div class="tw-flex tw-items-center tw-justify-center tw-gap-3">
          <div class="tw-font-medium">{{ t('title.affiliateStatus') }} :</div>
          <SwitchToggler
            v-model="data.is_active"
            :offLabel="AFFILIATE_STATUSES[0]"
            :onLabel="AFFILIATE_STATUSES[1]"
            :requiredConfirmation="isEditing"
            @askConfirmation="updateStatus"
          />
        </div>
      </template>
    </Container>
    <ConfirmUpdateStatusDialog
      ref="confirmUpdateStatusDialog"
      :affiliate="data"
      @confirm="confirmUpdateStatus"
    />
    <ConfirmEditDialog
      ref="confirmEditDialog"
      :affiliate="affiliateToEdit"
      @confirm="confirmEditAffiliate"
    />
    <ConfirmRemoveDialog
      ref="confirmRemoveDialog"
      :affiliate="affiliateToRemove"
      @confirm="removeNewAffiliate(affiliateToRemove?.id as string)"
    />
    <Dialog v-model:visible="confirming" type="success">
      <div class="tw-text-center">
        <div>{{ successMessage }}</div>
      </div>
      <template #action>
        <div class="tw-flex tw-items-center tw-justify-center tw-gap-2 tw-mt-6">
          <Button
            @click="handleSuccessfulClose"
            :label="t('common.close')"
            icon="fa-solid fa-xmark"
            rounded
            buttonType="rightSlash"
            class="c-btn-slate"
          />
        </div>
      </template>
    </Dialog>
    <SelectExistingModal
      :visible="isSelectExisting"
      @account="selectExisting"
      :unselect="isUnselectedExisting"
      :selectedAccount="newSiteAdmins"
    ></SelectExistingModal>
  </div>
</template>
<script lang="ts" setup>
import { computed, reactive, ref, watch } from 'vue'
import axios, { AxiosError } from 'axios'

import Container from '@/components/Container.vue'
import InlineDisplay from '@/components/InlineDisplay.vue'
import DataTable from '@/components/DataTable.vue'
import TitleBox from '@/components/TitleBox.vue'
import Dialog from '@/components/Dialog.vue'
import RichCell from '@/components/RichCell.vue'
import Header from '@/components/Header.vue'
import Message from 'primevue/message'
import ConfirmEditDialog from './components/ConfirmEditDialog.vue'
import ConfirmRemoveDialog from './components/ConfirmRemoveDialog.vue'
import NamingInstruction from './components/NamingInstruction.vue'
import ConfirmUpdateStatusDialog from './components/ConfirmUpdateStatusDialog.vue'
import DataBeforeChange from './components/DataBeforeChange.vue'
import SelectExistingModal from './components/SelectExistingModal.vue'
import SwitchToggler from '@/components/SwitchToggler.vue'
import SiteAdminButton from './components/SiteAdminButton.vue'

import type { IAffiliate } from '@/types/data'
import { AFFILIATE_FORM_INIT_STATE, AFFILIATE_STATUSES } from '@/assets/default'
import { IAccount } from '@/types/data'
import { ACCOUNT_FORM_INIT_STATE } from '@/assets/default'
import { IAffiliateForm } from '@/types/form'
import { getCSRFConfig } from '@/utils/auth'
import { DEFAULT_FILTERS_ALL } from '@/defaults/filtering'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

// Page Route ------------------------------------------------------------------------------------

const EDITING_ROUTES = ['editAffiliate']
const isEditing = computed(() => EDITING_ROUTES.includes(route.name as string))

const pageTitle = computed(() => {
  if (route.name === 'addAffiliate') return t('action.addAffiliate')
  if (route.name === 'editAffiliate') return t('action.editAffiliate')
})

// -----------------------------------------------------------------------------------------------

// Form ------------------------------------------------------------------------------------------

import { config } from './configs/formConfig'

// Data of affiliate form
const affiliateForm = reactive<IAffiliateForm>(config)

// Select Existing Account
function selectExisting(account: IAccount) {
  // If account is not selected, return
  if (!account) return

  // Assign reserved roles to the ACCOUNT_ROLE_CHOICES if it's not exist
  const roleGroups = ROLE_GROUP_TEMPLATE.map((t) => t.groupLabel)
  let reservedRoles: IChoice[] = []
  account.roles.forEach((role) => {
    if (!roleGroups.includes(role.system_role)) reservedRoles.push(createRoleChoice(role, true))
  })
  if (reservedRoles.length > 0) {
    ACCOUNT_ROLE_CHOICES.value = [
      { groupLabel: 'Reserved', items: reservedRoles },
      ...ACCOUNT_ROLE_CHOICES.value,
    ]
  }

  // Assign account data to the form except the affiliate field
  Object.entries(account).forEach(([key, val]) => {
    if (key == 'affiliate') return
    accountData[key as keyof IAccount] = val as never
  })

  // Set selected state
  isSelectedExisting.value = true
}

// Unselect Existing Account
const isUnselectedExisting = ref(false)
function unselectExisting() {
  resetAccountFormData(false)
  isSelectedExisting.value = false
  isUnselectedExisting.value = !isUnselectedExisting.value
}

// -----------------------------------------------------------------------------------------------

// Data of the table -----------------------------------------------------------------------------

import headers from './configs/headers.json'

import { useAffiliate } from '@/composables/affiliate'
const { getAffiliates } = useAffiliate()

const affiliates = ref<IAffiliate[]>([])
const newAffiliates = ref<IAffiliate[]>([])
const amount = computed(() => affiliates.value.length)
const additional = computed(() => newAffiliates.value.length)

// Remove new affiliate from the table (unsave)
function removeNewAffiliate(id: string) {
  newAffiliates.value = newAffiliates.value.filter((affiliate) => affiliate.id !== id)
}

async function initAffiliates() {
  try {
    const result = await getAffiliates(DEFAULT_FILTERS_ALL)
    affiliates.value = result
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    }
  } finally {
    setLoading(false)
  }
}

if (route.name === 'addAffiliate') initAffiliates()

// ------------------------------------------------------------------------------------------------

// Adding Affiliate -------------------------------------------------------------------------------

import dayjs from 'dayjs'

// Confirmation Modal
const confirming = ref(false)
const successMessage = ref<string>('')

// Data of the form
const data = reactive<IAffiliate>({ ...AFFILIATE_FORM_INIT_STATE })
const tempAffiliateInstance = ref<IAffiliate>()

// Reset data of the form to initial state
function resetAffiliateFormData() {
  isSiteAdminSection.value = false
  Object.entries(AFFILIATE_FORM_INIT_STATE).forEach(([key, val]) => {
    data[key as keyof IAffiliate] = val as never
  })
}

// [1/2] Go to site admin section
function addAffiliate() {
  displayMessage.value.isShown = false
  try {
    // Generate temporary id with timestamp
    data.id = `TEMP_${dayjs().unix()}`

    // Validation
    const validation = validateAffiliate(data)
    if (validation.error) throw validation.error

    // Check localized name, if not exist, duplicate English name
    tempAffiliateInstance.value = JSON.parse(JSON.stringify(data))

    // Set affiliate of the account (Clone to prevent reactivity after reset)
    accountData.affiliate = JSON.parse(JSON.stringify(data))

    // Switch to site admin section
    isSiteAdminSection.value = true
  } catch (error) {
    console.error(error)
    if (error instanceof ValidationError) {
      validationError.value = error
      displayMessage.value.message = t('error.invalidAffiliate')
    }
    displayMessage.value.isShown = true
  }
}

// ------------------------------------------------------------------------------------------------

// Adding Account ---------------------------------------------------------------------------------

import { useSiteAdminForm } from './composables/siteAdminForm'
const { fields: accountForm, ACCOUNT_ROLE_CHOICES } = useSiteAdminForm()

// Section of the form
const isSiteAdminSection = ref(false)

// Data of account form
const accountData = reactive<IAccount>({ ...ACCOUNT_FORM_INIT_STATE })

// Existing Account
const isSelectExisting = ref(false)
const isSelectedExisting = ref(false)

const newSiteAdmins = ref<IAccount[]>([])

// Reset data of the form to initial state
function resetAccountFormData(clearAffilateName: Boolean) {
  Object.entries(ACCOUNT_FORM_INIT_STATE).forEach(([key, val]) => {
    if (!clearAffilateName && key == 'affiliate') return
    accountData[key as keyof IAccount] = val as never
  })
}

// [2/2] Add new affiliate with account to the table (unsave)
function addAffiliateWithAccount() {
  try {
    // Validation
    const validation = validateAccount(accountData, {}, 'Site Admin')
    if (validation.error) throw validation.error

    // Push affiliate and account to the list
    if (tempAffiliateInstance.value) newAffiliates.value.push(tempAffiliateInstance.value)
    newSiteAdmins.value.push(JSON.parse(JSON.stringify(accountData)))

    // Reset form
    displayMessage.value.isShown = false
    unselectExisting()
    resetAffiliateFormData()
    resetAccountFormData(true)
  } catch (error) {
    if (error instanceof ValidationError) {
      const ve = error as ValidationError
      const invalidKeys = getInvalidKeys(ve)
      invalidKeys.forEach((k) => {
        accountValidationState[k as string].state = true
        const message = ve.details.find((d) => d.context?.label === k)?.message
        accountValidationState[k as string].message = message as string
      })
      displayMessage.value.message = t('error.invalidStaffProfile', {
        info: t('instruction.checkFormValidity'),
      })
    }
    displayMessage.value.isShown = true
  }
}

// Check disabled fields
function checkDisabledAccountFields(key: string) {
  if (key === 'roles') return false
  return isSelectedExisting.value
}

// Watch role change, undo if try to add same system_role
watch(
  () => accountData.roles,
  (newVal, oldVal) => {
    const systemRoleList = newVal.map((role) => role.system_role)
    const systemRoleSet = new Set(systemRoleList)
    if (systemRoleList.length === systemRoleSet.size) return
    accountData.roles = oldVal
  }
)

// ------------------------------------------------------------------------------------------------

// Edit added affiliate ---------------------------------------------------------------------------

const affiliateToEdit = ref<IAffiliate>()
const confirmEditDialog = ref()

function editAddedAffiliate(affiliate: IAffiliate) {
  affiliateToEdit.value = affiliate
  confirmEditDialog.value.visible = true
}

function confirmEditAffiliate() {
  const id = affiliateToEdit.value?.id
  if (!id) return
  // Apply specific affiliate and admin account to the form
  const affiliate = newAffiliates.value.find((affiliate) => affiliate.id === id)
  const account = newSiteAdmins.value.find((account) => account.affiliate.id === id)
  if (!affiliate || !account) return
  Object.entries(affiliate).forEach(([key, val]) => {
    // Prevent adding TH name if it's the same as EN name
    if (key === 'name_th' && val === affiliate.name_en) return
    // Assign to data
    data[key as keyof IAffiliate] = val as never
  })
  Object.entries(account).forEach(([key, val]) => {
    if (account.id != null) isSelectedExisting.value = true
    accountData[key as keyof IAccount] = val as never
  })
  isSiteAdminSection.value = false
  // Remove account from the table
  removeNewAffiliate(id)
}

// ------------------------------------------------------------------------------------------------

// Remove added affiliate -------------------------------------------------------------------------

const affiliateToRemove = ref<IAffiliate>()
const confirmRemoveDialog = ref()

function removeAddedAffiliate(affiliate: IAffiliate) {
  affiliateToRemove.value = affiliate
  confirmRemoveDialog.value.visible = true
}

// ------------------------------------------------------------------------------------------------

// Edting page ------------------------------------------------------------------------------------

import { ROLE_IDS } from '@/modules/role'

const dataBeforeChange = ref<IAffiliate>({ ...AFFILIATE_FORM_INIT_STATE })
const id = ref<string>()

async function getSpecificAffiliate(affiliateId: string) {
  try {
    const params = { params: { affiliate_id: affiliateId } }
    const result = await axios.get('/api/affiliate/info', params)
    Object.assign(data, result.data as IAffiliate)
    // Assign to dataBeforeChange
    dataBeforeChange.value = JSON.parse(JSON.stringify(data))
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    }
    displayMessage.value.isShown = true
  }
}

// Get Site Admin

const siteAdminBeforeChange = ref<IAccount>({ ...ACCOUNT_FORM_INIT_STATE })

async function getSiteAdmin() {
  const params = { role_id: ROLE_IDS['Site Admin'], affiliate_id: route.params.id }
  try {
    const result = await axios.get('/api/staff_account/list', { params })
    if (result.data[0]) siteAdminBeforeChange.value = JSON.parse(JSON.stringify(result.data[0]))
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    } else {
      displayMessage.value.message = t('error.unknown')
    }
    displayMessage.value.isShown = true
  }
}

// On editing page
if (route.name === 'editAffiliate') {
  ;(async () => {
    id.value = route.params.id as string
    await getSpecificAffiliate(id.value)
    await getSiteAdmin()
  })()
}

// -------------------------------------------------------------------------------------------------

// Confirm update status ---------------------------------------------------------------------------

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

// -------------------------------------------------------------------------------------------------

// Handle unsave changes or nothing changes --------------------------------------------------------

import { getInvalidKeys, setFormValidationStates, isDiffer, createRoleChoice } from '@/utils/form'

import { useDirty } from '@/composables/dirty'
const { setDirty, clearDirty, isDirty } = useDirty()

watch(data, () => {
  if (isEditing.value && isDiffer(dataBeforeChange.value, data)) setDirty()
})

// Handle successful close
function handleSuccessfulClose() {
  clearDirty()
  router.push({ name: 'affiliates' })
}

// ------------------------------------------------------------------------------------------------

// Validation -------------------------------------------------------------------------------------

import { ValidationError } from 'joi'
import { IFormValidationState } from '@/types/form'
import { validateAffiliate } from './validators/affiliate'
import { validateAccount } from '../account-form/validators/account'
import { scrollToTop } from '@/utils/screen'

const { isLoading: isSaveLoading, setLoading: setSaveLoading } = useLoading(false)

const dataKeys = Object.keys(AFFILIATE_FORM_INIT_STATE)
const validationState = reactive<IFormValidationState>(setFormValidationStates(dataKeys))

const accountDataKeys = Object.keys(ACCOUNT_FORM_INIT_STATE)
const accountValidationState = reactive<IFormValidationState>(
  setFormValidationStates(accountDataKeys)
)
const validationError = ref() // TODO: Assign type 'ValidationError' and fix type error on watching

// Validation + Submit Form
function submit() {
  // Prevent multiple submit
  if (isSaveLoading.value) return
  setSaveLoading(true)
  // Reset validation state
  validationError.value = undefined
  // Send submit request
  try {
    id.value = route.params.id as string
    const validation = validateAffiliate(data)
    if (validation.error) throw validation.error
    displayMessage.value.isShown = false
    saveSpecificAffiliate(id.value)
  } catch (error) {
    displayMessage.value.severity = 'error'
    if (error instanceof ValidationError) {
      validationError.value = error
      scrollToTop()
      displayMessage.value.message = t('error.invalidAffiliate')
    } else {
    }
    displayMessage.value.isShown = true
  } finally {
    setSaveLoading(false)
  }
}

watch(validationError, (ve: ValidationError) => {
  if (!ve) return
  const invalidKeys = getInvalidKeys(ve)
  invalidKeys.forEach((k) => {
    validationState[k as string].state = true
    const message = ve.details.find((d) => d.context?.label === k)?.message
    validationState[k as string].message = message as string
  })
})

// ------------------------------------------------------------------------------------------------

// Submit -----------------------------------------------------------------------------------------

import { useToast } from '@/composables/toast'
import { ROLE_GROUP_TEMPLATE } from '@/defaults/account'
import { IChoice } from '@/types'
const { showToast } = useToast()

async function saveNewAffiliate() {
  try {
    // Prevent multiple submission
    if (isSaveLoading.value) return
    setSaveLoading(true)

    // Send submit request
    let newAffiliatesList = newAffiliates.value.map((aff) => ({
      name_th: aff.name_th,
      name_en: aff.name_en,
      location: aff.location,
      type: aff.type,
      is_active: aff.is_active,
      primary_email: aff.primary_email,
    }))
    let newSiteAdminsList = newSiteAdmins.value.map((sa) => ({
      id: sa.id,
      first_name: sa.first_name,
      middle_name: sa.middle_name,
      last_name: sa.last_name,
      email: sa.email,
      inter_call_code: sa.inter_call_code,
      account_mobile: sa.account_mobile,
      roles: sa.roles,
      is_active: sa.is_active,
      affiliate: sa.affiliate.name_en,
    }))
    if (newAffiliatesList.length <= 0) return
    const body = { affiliates: newAffiliatesList, site_admins: newSiteAdminsList }
    const result = await axios.post(`/api/affiliate/info`, body, getCSRFConfig())

    // Set success message
    confirming.value = true
    successMessage.value = t('success.addAffiliate', { number: result.data.new_aff_length })

    // Show toast message
    if (!result.data.notified) return
    showToast('success', t('success.notifiedAffiliate'), t('instruction.notifyCreatedAffiliate'))
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    }
    displayMessage.value.isShown = true
  } finally {
    setSaveLoading(false)
  }
}

async function saveSpecificAffiliate(affiliateId: string) {
  try {
    const body = {
      id: affiliateId,
      name_en: data.name_en,
      name_th: data.name_th,
      location: data.location,
      type: data.type,
      primary_email: data.primary_email,
      is_active: data.is_active,
    }
    const result = await axios.put(`/api/affiliate/info`, body, getCSRFConfig())
    confirming.value = true
    successMessage.value = t('success.editAffiliate')
    // Show toast message
    if (!result.data.notified) return
    showToast('success', t('success.notifiedAffiliate'), t('instruction.notifyEditedAffiliate'))
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    }
    displayMessage.value.isShown = true
  }
}

// ------------------------------------------------------------------------------------------------
</script>
