<template>
  <div>
    <Container :title="pageTitle" icon="fa-solid fa-user" type="2Columns">
      <template #left>
        <template v-if="route.name === 'addAccount'">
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
          >
            <template #fullname="slotProps">
              {{ getFullname(slotProps.datatable.data) }}
            </template>
            <template #action="slotProps">
              <button
                v-if="slotProps.datatable.frozenRow"
                @click="removeNewAccount(slotProps.datatable.data.id)"
                class="c-btn-rose tw-w-8 tw-h-8 tw-rounded-lg tw-shadow"
              >
                <i class="fa-regular fa-trash-alt"></i>
              </button>
            </template>
          </DataTable>
        </template>
        <template v-else-if="route.name === 'editAccount'">
          <TitleBox :title="t('title.dataBeforeChange')" class="tw-mb-6" />
          <InlineDisplay
            v-for="(data, key) in dataBeforeChange"
            :title="t(headers.editDisplay[key].titleKey)"
            class="tw-my-6"
          >
            <template v-if="key === 'affiliate'">
              {{ affiliates.find((a) => a.id === data)?.name }}
            </template>
            <template v-else>{{ data }}</template>
          </InlineDisplay>
        </template>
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
            :label="t('common.save')"
            icon="fa-solid fa-floppy-disk"
            buttonType="rightSlash"
            rounded
            class="c-btn-pri"
          />
        </div>
      </template>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { computed, reactive, ref } from 'vue'
import Container from '@/components/Container.vue'
import InlineDisplay from '@/components/InlineDisplay.vue'
import DataTable from '@/components/DataTable.vue'
import TitleBox from '@/components/TitleBox.vue'

import { IAffiliateIdentifier, IAccount, IAccountDisplay } from '@/types/data'
import { USER_FORM_INITIATE_STATE } from '@/assets/default'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

const pageTitle = computed(() => {
  if (route.name === 'addAccount') return t('action.addAccount')
  if (route.name === 'editAccount') return t('action.editAccount')
})

// Data of the table
import headers from './configs/headers.json'
const accounts = ref<IAccount[]>([])
const newAccounts = ref<IAccount[]>([])
const amount = computed(() => accounts.value.length)
const additional = computed(() => newAccounts.value.length)
const partner = ref<string>('Foo Bar') // TODO: Getting main affiliate
// Get fullname of the account
function getFullname(account: IAccount) {
  return `${account.firstname} ${account.middlename} ${account.lastname}`
}
// Remove new account from the table (unsave)
function removeNewAccount(id: number) {
  const index = newAccounts.value.findIndex((account) => account.id === id)
  newAccounts.value.splice(index, 1)
}
// On adding page
if (route.name === 'addAccount') {
  // TODO: Getting list of accounts from API
  accounts.value = [
    {
      id: 1,
      firstname: 'Foo',
      lastname: 'Bar',
      middlename: 'Baz',
      email: 'a@bc.com',
      tel: '1234567890',
      affiliate: null,
      role: 'admin',
    },
  ]
}

// Data of the form
const data = reactive<IAccount>({ ...USER_FORM_INITIATE_STATE })
const dataBeforeChange = ref<IAccountDisplay>()
// TODO: Computed dataBeforeChange to format names to fullname
const EXCEPT_FIELDS = ['id', 'middlename', 'email', 'tel']
const isIncompleteForm = computed(() =>
  Object.entries(data).some(([key, val]) => {
    if (EXCEPT_FIELDS.includes(key)) return false
    return USER_FORM_INITIATE_STATE[key as keyof IAccount] === val
  })
)
// Reset data of the form to initial state
function resetFormData() {
  Object.entries(USER_FORM_INITIATE_STATE).forEach(([key, val]) => {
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
// On editing page
if (route.name === 'editAccount') {
  // TODO: Getting current affiliate data from API
  data.id = 1
  data.firstname = 'Foo'
  data.lastname = 'Bar'
  data.middlename = 'Baz'
  data.email = 'a@bc.com'
  data.tel = '1234567890'
  data.affiliate = 0
  data.role = 'Admin'
  // Replace with fullname
  const duplicated = JSON.parse(JSON.stringify(data))
  delete duplicated.firstname
  delete duplicated.lastname
  delete duplicated.middlename
  const duplicatedEntries: [string, any][] = Object.entries(duplicated)
  duplicatedEntries.splice(1, 0, ['fullname', getFullname(data)])
  dataBeforeChange.value = Object.fromEntries(duplicatedEntries) as IAccountDisplay
}

// Form config
import { IAccountForm } from '@/types/form'
import { config, setAffiliates } from './configs/formConfig'
const form = reactive<IAccountForm>(config)
// Getting list of affiliates
const affiliates = ref<IAffiliateIdentifier[]>([
  { id: 0, name: 'Matthew Morris' },
  { id: 1, name: 'John Smith' },
  { id: 2, name: 'Allen McBride' },
  { id: 3, name: 'Irene Peterson' },
])
setAffiliates(affiliates.value)
</script>
