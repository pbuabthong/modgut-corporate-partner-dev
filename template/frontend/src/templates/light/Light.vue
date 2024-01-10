<template>
  <div class="tw-bg-pri-50 tw-p-6 tw-min-h-screen">
    <Container bordered isLightTemplate>
      <template #title>
        <div class="tw-flex tw-flex-col md:tw-flex-row tw-gap-3 md:tw-items-center">
          <BothLogo />
          <div class="tw-whitespace-nowrap">
            <CurrentAffiliateTag />
          </div>
        </div>
      </template>
      <template #headerRight>
        <div class="tw-flex tw-items-center">
          <div>
            <LocaleSwitch />
          </div>
          <div v-if="isShown" class="sm:tw-border-l sm:tw-ml-6 sm:tw-pl-6 tw-pl-3">
            <Button
              @click="router.push({ name: 'dashboard' })"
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
import CurrentAffiliateTag from '@/components/built-in/CurrentAffiliateTag.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
import LocaleSwitch from '@/components/built-in/LocaleSwitch.vue'
import { computed } from 'vue'
const route = useRoute()
const router = useRouter()
const isShown = computed(() => !route.meta.cannotExit)
</script>
