<template>
  <div>
    <Container :title="t('title.accounts')" icon="fa-solid fa-user-doctor">
      <template #headerRight>
        <Button
          v-if="checkRightToAccess(['create_staff_account'])"
          @click="router.push({ name: 'addAccount' })"
          :label="t('action.addAccount')"
          icon="fa-solid fa-user-plus"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </template>
      <FilterPanel
        @search="handleSearch"
        :togglerValues="DEFAULT_ACTIVE_TOGGLER"
        :isLoading="isLoading"
      />
      <DataTable
        :data="accounts"
        :headers="headers"
        :filters="filters"
        :sortOrdering="sortOrderingMap"
        :sortKeysForValue="sortKeysForValue"
        :isLoading="isLoading"
        fullscreen
      >
        <template #col(roles)="slotProps">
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
          <RichCell v-if="slotProps.datatable.data.affiliate_id">
            <template #title>
              <a
                :href="
                  router.resolve({
                    name: 'viewAffiliate',
                    params: { id: slotProps.datatable.data.affiliate_id },
                  }).href
                "
                target="_blank"
                class="tw-underline tw-text-blue-500 tw-cursor-pointer"
              >
                {{ t('template', slotProps.datatable.data.affiliate) }}
              </a>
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
        <template #col(email)="slotProps">
          <RichCell
            v-if="slotProps.datatable.data.email || slotProps.datatable.data.account_mobile"
          >
            <template #title>{{ slotProps.datatable.data.email }}</template>
            <template #subtitle>{{ slotProps.datatable.data.account_mobile }}</template>
          </RichCell>
          <span v-else>-</span>
        </template>
        <template #action="slotProps">
          <div class="tw-flex tw-justify-end tw-gap-2">
            <button
              :key="accountAuthStore.id || 0"
              @click="handleViewProfile(slotProps.datatable.data.id)"
              v-tooltip:left="
                checkDisabledViewProfile(slotProps.datatable.data)
                  ? t('instruction.noRightToAccess')
                  : t('action.viewUserAccount')
              "
              :disabled="checkDisabledViewProfile(slotProps.datatable.data)"
              class="c-btn-slate-light c-btn-square tw-rounded-lg tw-shadow"
            >
              <i class="fa-solid fa-address-card"></i>
            </button>
          </div>
        </template>
      </DataTable>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import Container from '@/components/Container.vue'
import RichCell from '@/components/RichCell.vue'
import DataTable from '@/components/DataTable.vue'
import FilterPanel from '@/components/FilterPanel.vue'
import AdditionalRolesBadge from './components/AdditionalRolesBadge.vue'

import { IAccountDT } from '@/types/data'
import { checkRightToAccess } from '@/utils/auth'
import { getSystemRoles } from '@/utils/profile'
import { AFFILIATE_ROLES, PARTNER_ROLES } from '@/defaults/account'
import { DEFAULT_FILTERS, DEFAULT_STATUS_REPLACE_VALUES, DEFAULT_ACTIVE_TOGGLER } from '@/defaults/filtering'
import { IFilters } from '@/types'
import { replaceSearchTexts } from '@/utils/filtering'
import { getStatusClasses } from '@/utils/style'

import { useI18n } from 'vue-i18n'
const { t, locale: currentLocale } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading()

// Accounts Table -------------------------

import { useAccountTable } from './composables/accountTable'
const { headers } = useAccountTable()

// ----------------------------------------

// Filter ---------------------------------

const filters = ref<IFilters>({ ...DEFAULT_FILTERS })

function handleSearch({ searches, limit, toggles }: IFilters) {
  filters.value = { searches: replaceSearchTexts(searches, DEFAULT_STATUS_REPLACE_VALUES), limit, toggles }
  initAccountList()
}

// ----------------------------------------

// Accounts -------------------------------

import { useAccount } from '@/composables/account'
const { getAccountList, insertAccountDT } = useAccount()

const accounts = ref<IAccountDT[]>([])

async function initAccountList() {
  try {
    const result = await getAccountList(filters.value)
    accounts.value = insertAccountDT(result)
  } catch (error) {
    // TODO: handle error
    console.error(error)
  } finally {
    setLoading(false)
  }
}
initAccountList()

// -----------------------------------------

// View Profile ----------------------------

import { accountAuthStore } from '@/stores/auth'

function handleViewProfile(id: string) {
  // On matching current account ID, redirect to profile route
  if (id === accountAuthStore.id) return router.push({ name: 'profile' })
  // Otherwise, redirect to account route
  router.push({ name: 'account', params: { id } })
}

function checkDisabledViewProfile(account: IAccountDT) {
  const currentSystemRoles = getSystemRoles(accountAuthStore)
  const accountSystemRoles = getSystemRoles(account)
  const isExactlyAffiliateRole = currentSystemRoles.every((role) => AFFILIATE_ROLES.includes(role))
  const hasPartnerRole = accountSystemRoles.some((role) => PARTNER_ROLES.includes(role))
  if (isExactlyAffiliateRole && hasPartnerRole) return true
  return false
}

// Data Table Sorting ----------------------

import { SYSTEM_ROLE_ORDERING } from '@/defaults/sorting'

const sortOrderingMap = ref({
  roles: SYSTEM_ROLE_ORDERING,
  affiliate: [],
})

const sortKeysForValue = ref({
  roles: [0, 'system_role'],
  affiliate: [currentLocale.value],
})

// -----------------------------------------
</script>
