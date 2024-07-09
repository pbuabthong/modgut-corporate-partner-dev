<template>
  <div class="tw-bg-pri-50 tw-p-6 tw-min-h-screen">
    <Container bordered isLightTemplate>
      <template #title>
        <div class="tw-flex tw-flex-col lg:tw-flex-row lg:tw-items-center">
          <BothLogo />
          <div class="tw-whitespace-nowrap tw-mr-3">
            <CurrentAffiliateTag />
          </div>
        </div>
      </template>
      <template #headerRight>
        <div class="tw-flex tw-items-center">
          <div>
            <LocaleSwitch />
          </div>
          <div v-if="isShown" class="lg:tw-border-l lg:tw-ml-6 lg:tw-pl-6 tw-pl-3">
            <Button
              @click="
                router.push({ name: getDefaultLandingRoute(getSystemRoles(accountAuthStore)[0]) })
              "
              buttonType="rightSlash"
              :label="t('common.leave')"
              icon="fa-solid fa-xmark"
              rounded
              class="c-btn-slate"
            />
          </div>
        </div>
      </template>
      <div
        v-if="route.meta.showCurrentRegistration"
        :class="{
          'xl:tw-absolute xl:tw-right-0 xl:tw-mr-12 tw-mb-6': route.meta.floatCurrentRegistration,
          'tw-my-6': !route.meta.floatCurrentRegistration,
        }"
        class="tw-flex tw-justify-end"
      >
        <CurrentRegistrationInfo linebreak />
      </div>
      <RouterView />
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { computed } from 'vue'

import Container from '@/components/Container.vue'
import Button from '@/components/Button.vue'
import BothLogo from '@/components/built-in/BothLogo.vue'
import CurrentAffiliateTag from '@/components/built-in/CurrentAffiliateTag.vue'
import LocaleSwitch from '@/components/built-in/LocaleSwitch.vue'
import CurrentRegistrationInfo from './components/CurrentRegistrationInfo.vue'

import { getDefaultLandingRoute } from '@/utils/route'
import { getSystemRoles } from '@/utils/profile'
import { accountAuthStore } from '@/stores/auth'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const route = useRoute()
const router = useRouter()

const isShown = computed(() => !route.meta.cannotExit)
</script>
