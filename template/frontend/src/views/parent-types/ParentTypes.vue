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
        <JumboButton
          @click="
            router.push({
              name: 'registerNewParent',
              query: { ...route.query },
            })
          "
        >
          <i class="fa-solid fa-children tw-text-6xl"></i>
          <template #label>
            <div>
              <p>{{ t('title.addOrSelectParent[0]') }}</p>
              <p>{{ t('title.addOrSelectParent[1]') }}</p>
            </div>
          </template>
        </JumboButton>
        <JumboButton
          @click.native="
            router.push({ name: 'consentRequest', query: { channel: 'email', ...route.query } })
          "
          outlined
        >
          <i class="fa-solid fa-user tw-text-6xl"></i>
          <template #label>
            <div>
              <!-- TODO: Show real name and ID Number -->
              <p>xxxx</p>
              <div class="tw-text-base tw-mt-2">
                <p>{{ t('title.citizenId') }}</p>
                <p>xxxxxxxxxxxx12345</p>
              </div>
            </div>
          </template>
        </JumboButton>
      </div>
    </div>
  </div>
</template>

<script lang="ts" setup>
import { ref } from 'vue'
import JumboButton from '@/components/JumboButton.vue'

// Customer Data
import { useCustomer } from '@/composables/customer'
const { getCustomerInfo } = useCustomer()
import { ICustomerProfile } from '@/types/data'

import { getFullname } from '@/utils/profile'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

const formData = ref<ICustomerProfile>()

// Get customer information from API
async function initCustomerInfo() {
  const cid = parseInt(route.query.cid as string)
  // Fetch customer info

  formData.value = await getCustomerInfo(cid)

  if (formData.value.parent_id) {
    const pid = formData.value.parent_id
    // TODO: get existing customer: parent
  }
}

initCustomerInfo()
</script>
