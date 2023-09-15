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
          :frozenData="newAccounts"
          :headers="headers.addTable"
          size="sm"
          :paginator="false"
          noorder
        >
          <template #fullname="slotProps">
            {{ getFullname(slotProps.datatable.data) }}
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
        <div class="tw-w-5/6 tw-mx-auto">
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
          />
        </div>
      </template>
    </Container>
    <UnsaveDialog v-model:visible="isShownUnsave" @leave="router.push({ name: 'accounts' })" />
  </div>
</template>
<script lang="ts" setup>
import { computed, reactive, ref, watch } from 'vue'
import Container from '@/components/Container.vue'
import InlineDisplay from '@/components/InlineDisplay.vue'
import DataTable from '@/components/DataTable.vue'

import { IAffiliate, IAffiliateIdentifier, IAccount, IAccountDT } from '@/types/data'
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

// Form config
import { IAccountForm } from '@/types/form'
import { config, setAffiliates } from './configs/formConfig'
import mockAffiliates from '@/mocks/affiliates.json'
const form = reactive<IAccountForm>(config)
// TODO Getting list of affiliates from API
const affiliates = ref<IAffiliate[]>(mockAffiliates)
setAffiliates(affiliates.value as IAffiliateIdentifier[])

// Data of the table
import headers from './configs/headers.json'
const accounts = ref<IAccountDT[]>([])
const newAccounts = ref<IAccount[]>([])
const amount = computed(() => accounts.value.length)
const additional = computed(() => newAccounts.value.length)
const partner = ref<string>('Foo Bar') // TODO: Getting main affiliate
// Get fullname of the account
function getFullname(account: IAccount) {
  return `${account.first_name} ${account.middle_name} ${account.last_name}`
}
// Remove new account from the table (unsave)
function removeNewAccount(id: number) {
  const index = newAccounts.value.findIndex((account) => account.id === id)
  newAccounts.value.splice(index, 1)
}

// Data of the form
const data = reactive<IAccount>({ ...ACCOUNT_FORM_INITIATE_STATE })
// TODO: Computed dataBeforeChange to format names to fullname
const EXCEPT_FIELDS = ['id', 'middle_name', 'email', 'mobile']
const isIncompleteForm = computed(() =>
  Object.entries(data).some(([key, val]) => {
    if (EXCEPT_FIELDS.includes(key)) return false
    return ACCOUNT_FORM_INITIATE_STATE[key as keyof IAccount] === val
  })
)

// On adding page
import mockAccounts from '@/mocks/accounts.json'
if (route.name === 'addAccount') {
  // TODO: Getting list of accounts from API
  const result = mockAccounts as IAccount[]
  accounts.value = result.map((account) => ({
    id: account.id,
    fullname: getFullname(account),
    email: account.email,
    mobile: account.mobile,
    affiliate: account.affiliate?.name,
    location: account.affiliate?.location,
    role: account.role,
  })) as IAccountDT[]
  // Specify affiliate coming from query params
  const affiliateId = parseInt(route.query.affiliate as string)
  data.affiliate = affiliates.value.find((affiliate) => affiliate.id === affiliateId)
}

// Check if field is disabled
function checkDisableField(dataKey: string) {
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
import { isDirty, setDirty } from '@/utils/form'
const isShownUnsave = ref(false)
watch(data, () => !isDirty && setDirty(route))

// Handle cancle change
function handleCancelChange() {
  if (route.meta.isDirty) return (isShownUnsave.value = true)
  router.push({ name: 'accounts' })
}
</script>
