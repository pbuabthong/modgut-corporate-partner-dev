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
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <div v-for="(field, key) in fields" :class="field.span">
          <InputBox
            :id="(key as string)"
            :label="t(field.label)"
            v-model="data[field.dataKey]"
            :disabled="!isEditing"
          />
        </div>
      </div>
      <div v-if="isEditing" class="tw-flex tw-items-center tw-justify-end tw-gap-3 tw-mt-6">
        <Button
          @click="handleCancelChange"
          :label="t('common.cancel')"
          icon="fa-solid fa-xmark"
          buttonType="rightSlash"
          rounded
          class="c-btn-slate"
        />
        <Button
          @click="router.push({ name: 'profile' })"
          :label="t('common.save')"
          icon="fa-solid fa-floppy-disk"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </div>
    </Container>
    <UnsaveDialog v-model:visible="isShownUnsave" @leave="handleGoingBack" />
  </div>
</template>
<script lang="ts" setup>
import { computed, reactive, ref, watch } from 'vue'
import Button from '@/components/Button.vue'
import Container from '@/components/Container.vue'
import InputBox from '@/components/InputBox.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Form config
import { config } from './configs/formConfig'
const fields = reactive(config)

// Data
import { IAccountProfile, IAccount } from '@/types/data'
import { ACCOUNT_PROFILE_INITIATE_STATE } from '@/assets/default'
const data = reactive<IAccountProfile>(ACCOUNT_PROFILE_INITIATE_STATE)

// TODO Get data from API
import mockAccounts from '@/mocks/accounts.json'
const result = mockAccounts[0] as IAccount
Object.assign(data, {
  first_name: result.first_name,
  middle_name: result.middle_name,
  last_name: result.last_name,
  email: result.email,
  mobile: result.mobile,
  affiliate: result.affiliate?.name,
  location: result.affiliate?.location,
  role: result.role,
})

// Profile Editing
import { useRoute, useRouter } from 'vue-router'
const router = useRouter()
const route = useRoute()
const EDITING_ROUTES = ['editProfile', 'editAccount']
const isEditing = computed(() => EDITING_ROUTES.includes(route.name as string))

// Handle unsave changes
import UnsaveDialog from '@/components/built-in/UnsaveDialog.vue'
import { isDirty, setDirty } from '@/utils/form'
const isShownUnsave = ref(false)
watch(fields, () => isEditing && !isDirty && setDirty(route))

// Handle cancle change
function handleCancelChange() {
  if (route.meta.isDirty) return (isShownUnsave.value = true)
  handleGoingBack()
}

function handleGoingBack() {
  switch (route.name) {
    case 'editProfile':
      return router.push({ name: 'profile' })
    case 'editAccount':
      return router.push({ name: 'account' })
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

// Page Data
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
</script>
