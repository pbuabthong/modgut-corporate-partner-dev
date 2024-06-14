<template>
  <div>
    <Container
      mdColumn
      :title="t('title.affiliateInfo')"
      icon="fa-solid fa-building"
    >
      <template #headerRight>
        <div class="tw-flex sm:tw-flex-row tw-flex-col tw-gap-3 tw-items-end sm:tw-items-center">
          <SwitchToggler
            v-model="affiliate.is_active"
            :offLabel="AFFILIATE_STATUSES[0]"
            :onLabel="AFFILIATE_STATUSES[1]"
            disabled
            class="sm:tw-order-first tw-order-last"
          />
          <CButton
            v-if="rightToEditAffiliate"
            @click="router.push({ name: 'editAffiliate', params: { id: affiliate.id } })"
            :label="t('action.editAffiliate')"
            icon="fa-solid fa-pen-to-square"
            buttonType="rightSlash"
            rounded
            class="c-btn-pri"
          />
        </div>
      </template>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <div v-for="(field, key) in config" :class="field.span">
          <InputBox
            :id="key as string"
            :modelValue="affiliate[field.dataKey as keyof IAffiliate]"
            :label="t(field.label)"
            :badge="field.badge"
            :type="field.type"
            :options="field.options"
            :isI18n="field.isI18n"
            :required="field.required"
            :helpText="field.helpText && t(field.helpText)"
            :caseConverter="field.caseConverter"
            readOnly
            disabled
            class="tw-w-full"
          />
        </div>
      </div>
      <hr class="tw-my-6" />
      <div>
        <TitleBox
          :title="t('title.affiliateStaffInfo')"
          backgroundClass="tw-bg-pri-800 tw-text-white"
          class="tw-flex tw-mb-6"
        />
        <div>
          <div class="tw-grid tw-grid-cols-2 tw-gap-3 tw-mb-6">
            <InputBox
              id="siteAdmin"
              :modelValue="getFullname(siteAdmin)"
              :label="t('title.siteAdmin')"
              type="text"
              readOnly
              disabled
              class="tw-w-full"
            >
              <template #suffixButton>
                <Button
                  @click="router.push({ name: 'account', params: { id: siteAdmin.id } })"
                  v-tooltip="t('action.viewUserAccount')"
                  class="active:tw-scale-100 active:tw-bg-pri-900"
                >
                  <i class="fa-solid fa-address-card"></i>
                </Button>
              </template>
            </InputBox>
            <InputBox
              id="numberOfAccounts"
              :modelValue="accountTable.length"
              :label="t('title.numberOfAffiliateAccounts')"
              type="text"
              readOnly
              disabled
            />
          </div>
          <DataTable
            :data="accountTable"
            :headers="headers.addTable"
            size="sm"
            :rows="5"
            sortField="role"
            paginator
            noorder
          >
            <template #col(account_mobile)="slotProps">
              <div v-if="slotProps.datatable.data.inter_call_code">
                ({{ slotProps.datatable.data.inter_call_code }})
              </div>
              <div>{{ slotProps.datatable.data.account_mobile }}</div>
            </template>
            <template #col(role)="slotProps">
              <div class="tw-flex tw-items-center">
                <div class="tw-w-3/5">
                  <RichCell>
                    <template #title
                      ><p class="tw-text-ellipsis tw-overflow-hidden">
                        {{ slotProps.datatable.data.roles[0].display_role }}
                      </p></template
                    >
                    <template #subtitle
                      ><p class="tw-text-ellipsis tw-overflow-hidden">
                        {{ slotProps.datatable.data.roles[0].system_role }}
                      </p></template
                    >
                  </RichCell>
                </div>
                <AdditionalRolesBadge :roles="slotProps.datatable.data.roles" />
              </div>
            </template>
            <template #col(affiliate)="slotProps">
              <RichCell v-if="slotProps.datatable.data.affiliate">
                <template #title>
                  {{ t('template', slotProps.datatable.data.affiliate) }}
                </template>
                <template #subtitle>{{ slotProps.datatable.data.location }}</template>
              </RichCell>
              <span v-else>-</span>
            </template>
            <template #col(is_active)="slotProps">
              <div
                :class="getStatusClasses(slotProps.datatable.data.is_active)?.color"
                class="tw-flex tw-items-center"
              >
                <i
                  :class="getStatusClasses(slotProps.datatable.data.is_active)?.icon"
                  class="fa-solid tw-mr-1"
                ></i>
                <span>{{ slotProps.datatable.data.is_active ? 'Active' : 'Inactive' }}</span>
              </div>
            </template>
          </DataTable>
          <MaximumAccounts
            :maximumAccounts="maximumAccounts"
            :availableAccounts="availableAccounts"
            :affiliateName="t('template', { en: affiliate.name_en, th: affiliate.name_th })"
            noAdmin
            class="tw-mt-6"
          />
        </div>
      </div>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { computed, onBeforeMount } from 'vue'

import Button from 'primevue/button'
import CButton from '@/components/Button.vue'
import SwitchToggler from '@/components/SwitchToggler.vue'
import DataTable from '@/components/DataTable.vue'
import RichCell from '@/components/RichCell.vue'
import TitleBox from '@/components/TitleBox.vue'
import Container from '@/components/Container.vue'
import InputBox from '@/components/InputBox.vue'
import MaximumAccounts from '@/views/account-form/components/MaximumAccounts.vue'
import AdditionalRolesBadge from '@/views/accounts/components/AdditionalRolesBadge.vue'

import headers from '@/views/account-form/configs/headers.json'
import { IAffiliate } from '@/types/data'
import { getStatusClasses } from '@/utils/style'
import { AFFILIATE_STATUSES } from '@/defaults'

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Affiliate Info ------------------------------------------------------

import { useAffiliateInfo } from './composables/affiliateInfo'
import { getFullname } from '@/utils/profile'
import { checkRightToAccess } from '@/utils/auth'
const {
  config,
  affiliate,
  siteAdmin,
  accountTable,
  maximumAccounts,
  availableAccounts,
  loadAffiliateInfo,
} = useAffiliateInfo()

onBeforeMount(async () => {
  if (!route.params.id) return
  await loadAffiliateInfo(route.params.id as string)
})

// ---------------------------------------------------------------------

// Right to edit -------------------------------------------------------

const rightToEditAffiliate = computed(() => checkRightToAccess(['edit_affiliate']))

// ---------------------------------------------------------------------
</script>
