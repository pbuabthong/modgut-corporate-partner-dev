<template>
  <div>
    <Container :title="t('action.addAccount')" icon="fa-solid fa-user" type="2Columns">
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
          :paginator="false"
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
      </template>
      <template #right>
        <div class="sm:tw-w-5/6 tw-w-11/12 tw-mx-auto">
          <div class="tw-grid tw-grid-cols-6 tw-gap-3">
            <InputBox
              v-for="(field, key) in fields"
              v-model="data[field.dataKey]"
              :id="key"
              :label="t(field.label)"
              :type="field.type"
              :options="field.options"
              :showFilter="field.showFilter"
              :required="field.required"
              :helpText="field.helpText"
              :disabled="isLoading || checkDisableField(field.dataKey)"
              :class="field.span"
              class="tw-w-full"
            />
          </div>
          <div v-if="route.name === 'addAccount'" class="tw-mt-6 tw-pt-6 tw-border-t">
            <Button
              @click="addAccount"
              :label="t('common.add')"
              icon="fa-solid fa-plus"
              :disabled="isIncompleteForm"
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
import axios from 'axios'

import Container from '@/components/Container.vue'
import InlineDisplay from '@/components/InlineDisplay.vue'
import DataTable from '@/components/DataTable.vue'
import Dialog from '@/components/Dialog.vue'
import RichCell from '@/components/RichCell.vue'

import { IAffiliate, IAccount, IAccountDT } from '@/types/data'
import { ACCOUNT_FORM_INIT_STATE } from '@/assets/default'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading()

// Page -------------------------------------------------------------------

const successMessage = ref<string>('')
const successful = ref(false)

// ------------------------------------------------------------------------

// Form config ------------------------------------------------------------

import { areObjectsEqual } from '@/utils/form'

import { useAccountForm } from './composables/form'
const { fields, hasAffiliate } = useAccountForm()

// Data of the form
const data = reactive<IAccount>({ ...ACCOUNT_FORM_INIT_STATE })

// TODO: Computed dataBeforeChange to format names to fullname
const EXCEPT_FIELDS = ['id', 'middle_name', 'email', 'account_mobile', 'inter_call_code']
const isIncompleteForm = computed(() =>
  Object.entries(data).some(([key, val]) => {
    if (EXCEPT_FIELDS.includes(key)) return false
    // make val (proxy) to object to compare
    if (key == 'role')
      return areObjectsEqual(
        Object.assign({}, val),
        ACCOUNT_FORM_INIT_STATE[key as keyof IAccount]
      )
    return ACCOUNT_FORM_INIT_STATE[key as keyof IAccount] === val
  })
)

// Update `hasAffiliate` when `data.affiliate` is changed, for dynamic role choices
watch(
  () => data.affiliate,
  () => (hasAffiliate.value = !!data.affiliate)
)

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
  data.affiliate = affiliates.value.find((affiliate) => affiliate.id === affiliateId)
}

async function initAffiliates() {
  try {
    affiliates.value = await getAffiliates()
    setAffiliateOptions(affiliates.value)
    // affiliates length will be 1 if user is a specific staff of affiliate or
    // there is only one affiliate in system so auto pick is not that bad
    if (affiliates.value.length == 1) data.affiliate = affiliates.value[0]
  } catch (error) {
    // TODO: Handle error
    console.error(error)
  }
}

// ------------------------------------------------------------------------

// Data of the table ------------------------------------------------------

import headers from './configs/headers.json'

import { useAccount } from '@/composables/account'
const { getAccountList, insertAccountDT } = useAccount()

const accounts = ref<IAccountDT[]>([])
const newAccounts = ref<IAccount[]>([])
const amount = computed(() => accounts.value.length)
const additional = computed(() => newAccounts.value.length)

async function initAccounts() {
  const affiliateId = route.query.affiliate as string
  const result = await getAccountList(50, affiliateId)
  accounts.value = insertAccountDT(result)
}

// Remove new account from the table (unsave)
function removeNewAccount(id: string) {
  const index = newAccounts.value.findIndex((account) => account.id === id)
  newAccounts.value.splice(index, 1)
}

// ------------------------------------------------------------------------

// New staff --------------------------------------------------------------

import { accountAuthStore } from '@/stores/auth'
import { getCSRFConfig } from '@/utils/auth'

const newAccountsDT = computed(() => insertAccountDT(newAccounts.value))

const { isLoading: isSaveLoading, setLoading: setSaveLoading } = useLoading()
setSaveLoading(false)

async function saveNewStaff() {
  // Prevent multiple click
  if (isSaveLoading.value) return
  setSaveLoading(true)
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
      affiliate: account.affiliate?.name,
      role: account.role,
    }))
    if (newAccountsList.length > 0) {
      const body = { new_staffs: newAccountsList }
      const result = await axios.post('/api/staff_account/info', body, getCSRFConfig())
      successful.value = true
      successMessage.value = t('success.addStaffAccount', { number: result.data.new_staff_length })
    }
  } catch (error) {
    // TODO: Handle error
    console.error(error)
  } finally {
    setSaveLoading(false)
  }
}

// Check if field is disabled
function checkDisableField(dataKey: string) {
  // If user is a Site Admin then disable affiliate field
  if (accountAuthStore.system_role == 'Site Admin') return dataKey === 'affiliate'

  // Disable affiliate field if affiliate is specified in query params
  if (route.name === 'addAccount' && route.query.affiliate) return dataKey === 'affiliate'
}

// Reset data of the form to initial state
function resetFormData() {
  Object.entries(ACCOUNT_FORM_INIT_STATE).forEach(([key, val]) => {
    data[key as keyof IAccount] = val as never
  })
}
// Add new affiliate to the table (unsave)
function addAccount() {
  // Generate temporary id
  data.id = `TEMP${-(newAccounts.value.length + 1)}`
  const dataInstance = JSON.parse(JSON.stringify(data)) as IAccount
  newAccounts.value.push(dataInstance)
  resetFormData()
}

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
</script>
