<template>
  <div :key="route.fullPath">
    <Container :title="page.title" :icon="page.icon">
      <template #headerRight>
        <Button
          v-if="!isEditing"
          @click="router.push({ name: 'editProfile' })"
          :label="t('action.editProfile')"
          icon="fa-solid fa-pen-to-square"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </template>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <div v-for="(field, key) in fields" :class="field.colspan">
          <InputBox
            :id="(key as string)"
            :label="t(field.labelKey)"
            v-model="field.value"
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
    <UnsaveDialog v-model:visible="isShownUnsave" @leave="router.push({ name: 'profile' })" />
  </div>
</template>
<script lang="ts" setup>
import { computed, reactive, ref, watch } from 'vue'
import Button from '@/components/Button.vue'
import Container from '@/components/Container.vue'
import InputBox from '@/components/InputBox.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

interface IProfileField {
  labelKey: string
  colspan: string
  value: any
}

interface IProfileFields {
  [key: string]: IProfileField
}

const fields: IProfileFields = reactive({
  title: { labelKey: 'title.nameTitle', colspan: 'tw-col-span-2', value: '' },
  firstname: { labelKey: 'title.firstname', colspan: 'tw-col-span-3', value: '' },
  middlename: { labelKey: 'title.middlename', colspan: 'tw-col-span-3', value: '' },
  lastname: { labelKey: 'title.lastname', colspan: 'tw-col-span-4', value: '' },
  partner: { labelKey: 'title.partner', colspan: 'tw-col-span-6', value: '' },
  affiliate: { labelKey: 'title.affiliate', colspan: 'tw-col-span-6', value: '' },
  email: { labelKey: 'title.email', colspan: 'tw-col-span-6', value: '' },
  phone: { labelKey: 'title.tel', colspan: 'tw-col-span-6', value: '' },
})

// Profile Editing
import { useRoute, useRouter } from 'vue-router'
const router = useRouter()
const route = useRoute()
const isEditing = computed(() => route.name === 'editProfile')

// Handle unsave changes
import UnsaveDialog from '@/components/built-in/UnsaveDialog.vue'
import { isDirty, setDirty } from '@/utils/form'
const isShownUnsave = ref(false)
watch(fields, () => isEditing && !isDirty && setDirty(route))

// Handle cancle change
function handleCancelChange() {
  if (route.meta.isDirty) return (isShownUnsave.value = true)
  router.push({ name: 'profile' })
}

// Page Data
const page = computed(() => ({
  title: isEditing.value ? t('action.editProfile') : t('title.myProfile'),
  icon: isEditing.value ? 'fa-solid fa-pen-to-square' : 'fa-solid fa-user',
}))
</script>
