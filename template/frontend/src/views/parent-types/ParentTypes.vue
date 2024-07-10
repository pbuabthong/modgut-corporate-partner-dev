<template>
  <div class="tw-relative">
    <div class="tw-py-12">
      <div class="sm:tw-text-2xl tw-text-xl tw-font-medium tw-text-center tw-mb-12">
        {{ t('instruction.selectParentType[0]') }}<br />
        {{ t('instruction.selectParentType[1]') }}
      </div>
      <div
        class="tw-flex sm:tw-flex-row tw-flex-col tw-items-center sm:tw-items-stretch tw-justify-center sm:tw-gap-12 tw-gap-6"
      >
        <JumboButton v-if="checkRightToAccess(['create_customer'])" @click="handleRegisterNewParent">
          <i class="fa-solid fa-children tw-text-6xl"></i>
          <template #label>
            <div>
              <p>{{ t('title.addOrSelectParent[0]') }}</p>
              <p>{{ t('title.addOrSelectParent[1]') }}</p>
            </div>
          </template>
        </JumboButton>
        <JumboButton @click="handleExistingParent" outlined>
          <i class="fa-solid fa-user tw-text-6xl"></i>
          <template #label>
            <div>
              <p>
                {{ storedCustomerIdentifier.parent_fullname }}
              </p>
              <div class="tw-text-base tw-mt-2">
                <p>{{ t('title.citizenId') }}</p>
                <p>{{ storedCustomerIdentifier.parent_identification_card_number }}</p>
              </div>
            </div>
          </template>
        </JumboButton>
      </div>
    </div>
    <div class="tw-flex tw-justify-between tw-items-center tw-mt-6">
      <Button
        v-if="checkDisabledGoingBack()"
        @click="router.go(-1)"
        buttonType="leftSlash"
        :label="t('common.previous')"
        icon="fa-solid fa-caret-left"
        rounded
        class="c-btn-slate"
      />
    </div>
  </div>
</template>
<script lang="ts" setup>
import { computed, onBeforeMount } from 'vue'

import JumboButton from '@/components/JumboButton.vue'

import { checkRightToAccess } from '@/utils/auth'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

// Customer Information --------------------------------------------------

import {
  storedCustomer,
  storedParent,
  storedCustomerIdentifier,
  clearStoredParent,
} from '@/stores/kitRegistration'

import { useCustomer } from '@/composables/customer'
const { customerProfile, getCustomerInfo, getPermissionStatus } = useCustomer()

const cid = computed(() => parseInt(route.query.cid as string))

onBeforeMount(async () => {
  // If parent_id exists but parent_profile does not, fetch parent_profile
  if (customerProfile.value.parent_id && !customerProfile.value.parent_profile?.id) return
  await getCustomerInfo(cid.value)
  storedCustomer.value = JSON.parse(JSON.stringify(customerProfile.value))
  storedParent.value = JSON.parse(JSON.stringify(customerProfile.value.parent_profile))
})

// -----------------------------------------------------------------------

// Handle Select Parent --------------------------------------------------

function handleRegisterNewParent() {
  clearStoredParent()
  router.push({
    name: 'registerNewParent',
    query: { ...route.query },
  })
}

async function handleExistingParent() {
  if (!cid.value) return

  // Get permission status
  const permissionStatus = await getPermissionStatus(cid.value)

  // Conditionally route to page
  if (permissionStatus.__is_fully_active)
    return router.push({ name: 'registerKit', query: { ...route.query } })
  router.push({ name: 'consentTypes', query: { ...route.query } })
}

// -----------------------------------------------------------------------

// Navigator -------------------------------------------------------------

import { useRouteMetadata } from '@/composables/routeMetadata'
const { lastRouteName } = useRouteMetadata()

function checkDisabledGoingBack() {
  // Disable going back if coming from registerCustomerBasicInfo
  if (lastRouteName.value === 'registerCustomerBasicInfo') return false
  return true
}

// -----------------------------------------------------------------------
</script>
