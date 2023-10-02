<template>
  <div class="tw-bg-pri-50 tw-p-6 tw-min-h-screen">
    <Container bordered>
      <template #title>
        <div class="tw-inline-flex tw-items-baseline">
          <div
            class="tw-w-48 tw-h-12 tw-flex tw-items-center tw-overflow-hidden tw-border-r tw-px-3"
          >
            <img src="/images/logo.webp" alt="Partner Logo" />
          </div>
          <PartnerLogo src="\images\labMove_logo.png" color="tw-bg-green-200/20" class="tw-mx-3" />
        </div>
        <BothLogo />
      </template>
      <template #headerRight>
        <div class="tw-flex tw-items-center">
          <div>
            <LocaleSwitch />
          </div>
          <div v-if="isShown" class="tw-border-l tw-ml-6 tw-pl-6">
            <Button
              @click="router.push({ name: 'home' })"
              buttonType="rightSlash"
              :label="t('common.leave')"
              icon="fa-solid fa-xmark"
              rounded
              class="c-btn-slate"
            />
          </div>
        </div>
      </template>
      <RouterView />
    </Container>
  </div>
</template>
<script lang="ts" setup>
import Container from '@/components/Container.vue'
import Button from '@/components/Button.vue'
import BothLogo from '@/components/built-in/BothLogo.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
import LocaleSwitch from '@/components/built-in/LocaleSwitch.vue'
import { computed } from 'vue'
const route = useRoute()
const router = useRouter()
const isShown = computed(() => !route.meta.cannotExit)
</script>
