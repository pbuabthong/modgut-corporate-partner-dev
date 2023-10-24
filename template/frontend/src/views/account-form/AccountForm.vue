<template>
  <div>
    <Container :title="pageTitle" icon="fa-solid fa-user" type="2Columns">
      <template #left>
        <InlineDisplay :title="t('title.partner')" size="lg" class="tw-mb-6">
          {{ partner }}
        </InlineDisplay>
        <InlineDisplay :title="t('title.accountAmount')" size="lg" class="tw-mb-6">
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
              v-for="(field, key) in form"
              v-model="data[field.dataKey]"
              :id="key"
              :label="t(field.label)"
              :type="field.type"
              :options="field.options"
              :showFilter="field.showFilter"
              :required="field.required"
              :disabled="checkDisableField(field.dataKey)"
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
            @click="handleCancelChange"
            :label="t('common.cancel')"
            icon="fa-solid fa-xmark"
            buttonType="rightSlash"
            rounded
            class="c-btn-slate"
          />
          <Button
            :label="t('common.save')"
            icon="fa-solid fa-floppy-disk"
            buttonType="rightSlash"
            rounded
            class="c-btn-pri"
            @click="saveNewStaff"
            :disabled="!newAccountsDT.length"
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
    <UnsaveDialog v-model:visible="isShownUnsave" @leave="router.push({ name: 'accounts' })" />
  </div>
</template>
<script lang="ts" setup>
import { computed, reactive, ref, watch } from 'vue'
import Container from '@/components/Container.vue'
import InlineDisplay from '@/components/InlineDisplay.vue'
import DataTable from '@/components/DataTable.vue'
import Dialog from '@/components/Dialog.vue'

import { IAffiliate, IAccount, IAccountDT } from '@/types/data'
import { ACCOUNT_FORM_INITIATE_STATE } from '@/assets/default'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

const pageTitle = computed(() => {
  if (route.name === 'addAccount') return t('action.addAccount')
  if (route.name === 'editAccount') return t('action.editAccount')
})
const successMessage = ref<string>('')
const successful = ref(false)

// Form config ------------------------------------------------------------
import { IAccountForm } from '@/types/form'
import { config } from './configs/formConfig'
import axios from 'axios'

const form = reactive<IAccountForm>(config)

// Data of the form
const data = reactive<IAccount>({ ...ACCOUNT_FORM_INITIATE_STATE })
// TODO: Computed dataBeforeChange to format names to fullname
const EXCEPT_FIELDS = ['id', 'middle_name', 'email', 'account_mobile', 'inter_call_code']
const isIncompleteForm = computed(() =>
  Object.entries(data).some(([key, val]) => {
    if (EXCEPT_FIELDS.includes(key)) return false
    // make val (proxy) to object to compare
    if(key == 'role') return areObjectsEqual(Object.assign({}, val), ACCOUNT_FORM_INITIATE_STATE[key as keyof IAccount])   
    return ACCOUNT_FORM_INITIATE_STATE[key as keyof IAccount] === val
  })
)

function areObjectsEqual(obj1:any, obj2:any) {
  const keys1 = Object.keys(obj1);
  const keys2 = Object.keys(obj2);

  if (keys1.length !== keys2.length) {
    return false;
  }

  for (const key of keys1) {
    if (obj1[key] !== obj2[key]) {
      return false;
    }
  }

  return true;
}
// ------------------------------------------------------------------------

// Affiliate --------------------------------------------------------------

import { getAffiliates, setAffiliateOptions } from '@/modules/affiliate'

const affiliates = ref<IAffiliate[]>([])

async function initAffiliates() {
  try {
    affiliates.value = await getAffiliates()
    setAffiliateOptions(affiliates.value)
  } catch (error) {
    // TODO: Handle error
    console.log(`Error getting affiliates.`)
  }
}
initAffiliates()

// ------------------------------------------------------------------------

// Data of the table ------------------------------------------------------

import headers from './configs/headers.json'

const accounts = ref<IAccountDT[]>([])
const newAccounts = ref<IAccount[]>([])
const amount = computed(() => accounts.value.length)
const additional = computed(() => newAccounts.value.length)

// Remove new account from the table (unsave)
function removeNewAccount(id: number) {
  const index = newAccounts.value.findIndex((account) => account.id === id)
  newAccounts.value.splice(index, 1)
}

// ------------------------------------------------------------------------

// Partner ----------------------------------------------------------------

const partner = ref<string>('')

async function getPartner() {
  try {
    const params = { params: { partner_id: accountAuthStore.partner_id } }
    const result = await axios.get('/api/partner/name', params)
    partner.value = result.data.name
  } catch (error) {
    // TODO: Handle error
    console.log(`Error getting partner's name.`)
  }
}
getPartner()

// ------------------------------------------------------------------------

// Adding Page ------------------------------------------------------------

import { getAccountList, insertAccountDT } from '@/modules/account'
import { getAccountInfo } from '@/utils/auth'
const affiliateId = ref<number>()

async function getAffiliateID() {
  const accountInfo = await getAccountInfo()
  affiliateId.value = ['Super Admin', 'Super Super Admin'].includes(accountAuthStore.system_role) ? undefined : accountInfo.affiliate_id
  await getAccountList(50, affiliateId.value).then(
    (result) => (accounts.value = insertAccountDT(result))
  )
  data.affiliate = affiliates.value.find((affiliate) => affiliate.id === affiliateId.value)
}

if (route.name === 'addAccount') {
  getAffiliateID()
}

// ------------------------------------------------------------------------

// New staff --------------------------------------------------------------

const newAccountsDT = computed(() => insertAccountDT(newAccounts.value))

async function saveNewStaff() {
  try {
    let newAccountsList = newAccounts.value.map((account) => ({
      id: account.id as number,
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
      successMessage.value = t('success.addStaffAccount', { amount: result.data.new_staff_length })
    }
  } catch (error) {
    console.log(`Error getting existing staffs.`)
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
  Object.entries(ACCOUNT_FORM_INITIATE_STATE).forEach(([key, val]) => {
    data[key as keyof IAccount] = val as never
  })
}
// Add new affiliate to the table (unsave)
function addAccount() {
  // Generate temporary id
  data.id = -(newAccounts.value.length + 1)
  const dataInstance = JSON.parse(JSON.stringify(data)) as IAccount
  newAccounts.value.push(dataInstance)
  resetFormData()
}

// Handle unsave changes
import UnsaveDialog from '@/components/built-in/UnsaveDialog.vue'
import { cleanDirty, isDirty, setDirty } from '@/utils/form'
import { accountAuthStore } from '@/stores/auth'
import RichCell from '@/components/RichCell.vue'
import { getCSRFConfig } from '@/utils/auth'
const isShownUnsave = ref(false)
watch(data, () => !isDirty && setDirty(route))

// Handle cancle change
function handleCancelChange() {
  if (route.meta.isDirty) return (isShownUnsave.value = true)
  router.push({ name: 'accounts' })
}

// Handle leave on successful
function handleSuccessfulLeave() {
  cleanDirty(route)
  router.push({ name: 'accounts' })
}

// ------------------------------------------------------------------------
</script>
