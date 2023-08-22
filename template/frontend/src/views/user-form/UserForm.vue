<template>
  <div>
    <Container :title="pageTitle" icon="fa-solid fa-user" type="2Columns">
      <template #left>
        <template v-if="route.name === 'addUser'">
          <InlineDisplay :title="t('title.affiliateAmount')" size="lg" class="tw-mb-6">
            {{ amount }}
          </InlineDisplay>
          <DataTable
            :data="users"
            :headers="headers.addTable"
            size="sm"
            :paginator="false"
          ></DataTable>
        </template>
        <template v-else-if="route.name === 'editUser'">
          <TitleBox :title="t('title.dataBeforeChange')" class="tw-mb-6" />
          <InlineDisplay
            v-for="(data, key) in dataBeforeChange"
            :title="t(headers.editDisplay[key].titleKey)"
            class="tw-my-6"
          >
            {{ data }}
          </InlineDisplay>
        </template>
      </template>
      <template #right>
        <div class="tw-w-5/6 tw-mx-auto">
          <div class="tw-grid tw-grid-cols-6 tw-gap-3">
            <InputBox
              v-for="(field, key) in form"
              v-model="field.data"
              :id="key"
              :label="field.label"
              :required="field.required"
              :class="field.span"
              class="tw-w-full"
            />
          </div>
          <div v-if="route.name === 'addUser'" class="tw-mt-6 tw-pt-6 tw-border-t">
            <Button
              @click="addUser"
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
            @click="router.push({ name: 'users' })"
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

import { IUser, IUserDisplay } from '@/types/data'
import { USER_FORM_INITIATE_STATE } from '@/assets/default'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import headers from './json/headers.json'
const users = ref<IUser[]>([])
const amount = computed(() => users.value.length)

const pageTitle = computed(() => {
  if (route.name === 'addUser') return t('action.addUser')
  if (route.name === 'editUser') return t('action.editUser')
})

const data = reactive<IUser>({ ...USER_FORM_INITIATE_STATE })
const dataBeforeChange = ref<IUserDisplay>()
const dataFullname = computed(() => `${data.firstname} ${data.middlename} ${data.lastname}`)
// TODO: Computed dataBeforeChange to format names to fullname
const EXCEPT_FIELDS = ['id', 'middlename', 'email', 'tel']
const isIncompleteForm = computed(() =>
  Object.entries(data).some(([key, val]) => {
    if (EXCEPT_FIELDS.includes(key)) return false
    return USER_FORM_INITIATE_STATE[key as keyof IUser] === val
  })
)

// Form config
const form = reactive({
  firstname: {
    data: data.firstname,
    label: t('title.firstname'),
    required: true,
    span: 'tw-col-span-2'
  },
  middlename: {
    data: data.middlename,
    label: t('title.middlename'),
    required: false,
    span: 'tw-col-span-2'
  },
  lastname: {
    data: data.lastname,
    label: t('title.lastname'),
    required: true,
    span: 'tw-col-span-2'
  },
  email: {
    data: data.email,
    label: t('title.email'),
    required: true,
    span: 'tw-col-span-3'
  },
  tel: {
    data: data.tel,
    label: t('title.tel'),
    required: true,
    span: 'tw-col-span-3'
  },
  affiliate: {
    data: data.affiliate,
    label: t('title.affiliate'),
    required: true,
    span: 'tw-col-span-6'
  },
  role: {
    data: data.role,
    label: t('title.role'),
    required: true,
    span: 'tw-col-span-6'
  },
})

// Reset data of the form to initial state
function resetFormData() {
  Object.entries(USER_FORM_INITIATE_STATE).forEach(([key, val]) => {
    data[key as keyof IUser] = val as never
  })
}

// Add new affiliate to the table (unsave)
function addUser() {
  const dataInstance = JSON.parse(JSON.stringify(data)) as IUser
  users.value.push(dataInstance)
  resetFormData()
}

if (route.name === 'addUser') {
  // TODO: Getting list of users from API
  users.value = [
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

if (route.name === 'editUser') {
  // TODO: Getting current affiliate data from API
  data.id = 1
  data.firstname = 'Foo'
  data.lastname = 'Bar'
  data.middlename = 'Baz'
  data.email = 'a@bc.com'
  data.tel = '1234567890'
  data.affiliate = null
  data.role = 'admin'
  dataBeforeChange.value = {
    id: data.id,
    fullname: dataFullname.value,
    email: data.email,
    tel: data.tel,
    affiliate: data.affiliate,
    role: data.role,
  }
}
</script>
