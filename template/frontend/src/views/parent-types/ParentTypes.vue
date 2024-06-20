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
        <JumboButton @click="handleRegisterNewParent">
          <i class="fa-solid fa-children tw-text-6xl"></i>
          <template #label>
            <div>
              <p>{{ t('title.addOrSelectParent[0]') }}</p>
              <p>{{ t('title.addOrSelectParent[1]') }}</p>
            </div>
          </template>
        </JumboButton>
        <JumboButton
          @click.native="router.push({ name: 'consentTypes', query: { ...route.query } })"
          outlined
        >
          <i class="fa-solid fa-user tw-text-6xl"></i>
          <template #label>
            <div>
              <p>
                {{
                  appendNameTitle(
                    storedCustomerIdentifier.parent_fullname,
                    storedCustomerIdentifier.parent_titleI18N
                  )
                }}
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
import JumboButton from '@/components/JumboButton.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useFormatter } from '@/composables/formatter'
const { appendNameTitle } = useFormatter()

// Customer Information --------------------------------------------------

import { storedCustomerIdentifier, clearStoredParent } from '@/stores/kitRegistration'

// -----------------------------------------------------------------------

// Handle new Parent -----------------------------------------------------

function handleRegisterNewParent() {
  clearStoredParent()
  router.push({
    name: 'registerNewParent',
    query: { ...route.query },
  })
}

// -----------------------------------------------------------------------
</script>
