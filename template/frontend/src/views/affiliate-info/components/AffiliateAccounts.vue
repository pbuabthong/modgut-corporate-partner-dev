<template>
  <div>
    <Container :title="t('title.affiliateStaffInfo')" icon="fa-solid fa-user-doctor" bordered>
        <div>
          <div class="tw-grid tw-grid-cols-1 md:tw-grid-cols-2 tw-gap-3 tw-mb-6">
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
              :modelValue="accounts.length"
              :label="t('title.numberOfAffiliateAccounts')"
              type="text"
              readOnly
              disabled
            />
          </div>
          <DataTable
            :data="accounts"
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
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { PropType } from 'vue'

defineProps({
  affiliate: { type: Object as PropType<IAffiliate>, required: true },
  siteAdmin: { type: Object as PropType<IAccount>, required: true },
  accounts: { type: Array as PropType<IAccountDT[]>, required: true },
  maximumAccounts: { type: Object as PropType<IMaximumAccounts>, required: true },
  availableAccounts: { type: Object as PropType<IMaximumAccounts>, required: true },
})

import Button from 'primevue/button'
import Container from '@/components/Container.vue'
import DataTable from '@/components/DataTable.vue'
import RichCell from '@/components/RichCell.vue'
import MaximumAccounts from '@/views/account-form/components/MaximumAccounts.vue'
import AdditionalRolesBadge from '@/views/accounts/components/AdditionalRolesBadge.vue'

import headers from '@/views/account-form/configs/headers.json'
import { getStatusClasses } from '@/utils/style'
import { IAccount, IAccountDT, IAffiliate, IMaximumAccounts } from '@/types/data'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import { useName } from '@/composables/name'
const { getFullname } = useName()
</script>
