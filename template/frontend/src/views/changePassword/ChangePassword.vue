<template>
  <Container :title="t('title.changePassword')" icon="fa-solid fa-key" type="2Columns">
    <template #left>
      <div class="tw-flex tw-flex-col tw-gap-6">
        <span class="tw-flex tw-flex-col tw-gap-2">
          <InlineDisplay :title="t('title.fullname')"><span class="tw-text-lg tw-font-semibold">{{ getFullname(accountAuthStore) }}</span></InlineDisplay>
          <InlineDisplay :title="t('title.email')"><span class="tw-font-semibold tw-text-teal-800">afbc@mail.com</span></InlineDisplay>
        </span>
        <span>{{ t('instruction.changePassword') }}</span>
        <span>
          <div class="tw-font-semibold tw-mb-3">
            {{ t('instruction.passwordPolicy.passwordPolicy') }}
          </div>
          <ul class="tw-list-disc tw-flex tw-flex-col tw-gap-2 tw-pl-5">
            <li>{{ t('instruction.passwordPolicy.list[0]') }}</li>
            <li>{{ t('instruction.passwordPolicy.list[1]') }}</li>
            <li>{{ t('instruction.passwordPolicy.list[2]') }}</li>
            <li>{{ t('instruction.passwordPolicy.list[3]') }}</li>
            <li>{{ t('instruction.passwordPolicy.list[4]') }}</li>
            <li>{{ t('instruction.passwordPolicy.list[5]') }}</li>
          </ul>
        </span>
      </div>
    </template>
    <template #right>
      <div class="tw-grid tw-grid-cols tw-gap-6">
        <InputBox
          v-model="currentPassword"
          id="currentPassword"
          :label="t('title.currentPassword')"
          type="password"
          class="tw-w-full lg:tw-col-span-2 sm:tw-col-span-6 tw-col-span-12"
        ></InputBox>
        <InputBox
          v-model="newPassword"
          id="newPassword"
          :label="t('title.newPassword')"
          type="password"
          class="tw-w-full lg:tw-col-span-2 sm:tw-col-span-6 tw-col-span-12"
        ></InputBox>
        <InputBox
          v-model="reTypeNewPassword"
          id="retype_new_password"
          :label="t('title.reTypeNewPassword')"
          type="password"
          class="tw-w-full lg:tw-col-span-2 sm:tw-col-span-6 tw-col-span-12"
        ></InputBox>
      </div>
      <div class="tw-flex tw-items-center tw-justify-end tw-gap-3 tw-mt-16">
        <Button
          @click="handleGoingBack"
          :label="t('common.cancel')"
          icon="fa-solid fa-xmark"
          buttonType="rightSlash"
          rounded
          class="c-btn-slate"
        />
        <Button
          @click="submit"
          :label="t('common.save')"
          icon="fa-solid fa-floppy-disk"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </div>
    </template>
  </Container>
</template>

<script lang="ts" setup>
import Container from '@/components/Container.vue'
import InlineDisplay from '@/components/InlineDisplay.vue'
import InputBox from '@/components/InputBox.vue'
import Button from '@/components/Button.vue'
import { ref } from 'vue'
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { accountAuthStore } from '@/stores/auth'
import { getFullname } from '@/utils/profile'

const currentPassword = ref('')
const newPassword = ref('')
const reTypeNewPassword = ref('')
// const passwordStatus = computed(() => {
//     return currentPassword?'tw-text-emerald-600':'tw-text-black'
// })

import { useRouter } from 'vue-router'
const router = useRouter()
function handleGoingBack(){
    return router.push({ name: 'dashboard' })
}

function submit(){

}
</script>
