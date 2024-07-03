<template>
  <div>
    <div
      v-show="requireChecking"
      :class="{ '-tw-translate-y-32': !requireChecking }"
      class="tw-fixed tw-top-6 tw-inset-x-0 tw-w-full tw-flex tw-justify-center tw-duration-150"
    >
      <button
        @click="checkExistingCustomer"
        :class="{
          'c-btn-amber-light': !isChecked,
          'c-btn-emerald-light tw-cursor-default': isChecked,
        }"
        class="tw-px-6 tw-py-3 tw-rounded-full"
      >
        <span v-if="isChecked">
          <i class="fa-solid fa-circle-check tw-mr-1"></i>
        </span>
        <span v-else>
          <i class="fa-solid fa-user-check tw-mr-1"></i>
        </span>
        {{ isChecked ? t('title.existingCustomerChecked') : t('title.existingCustomerCheck') }}
      </button>
    </div>
    <Dialog
      :visible="isExisting && !chosen"
      :header="t('title.existingCustomerFound')"
      :closable="false"
      class="tw-min-w-[48rem]"
    >
      <div class="tw-text-center tw-mb-6">{{ t('instruction.chooseExistingCustomer') }}</div>
      <DataTable
        :data="existings"
        :headers="headers"
        v-model:selected="selected"
        dataKey="id"
        :paginator="false"
        sortable
        :sortField="accountTypeSortMode"
        noorder
        selectable
      >
        <template #col(is_partner_customer)="slotProps">
          <div class="tw-flex tw-gap-3">
            <div
              v-if="slotProps.datatable.data.is_unregistered"
              class="tw-text-slate-500 tw-text-center"
            >
              <span v-tooltip="{ value: t('instruction.isUnregisteredCustomer') }">
                <i class="fa-solid fa-signature"></i>
              </span>
            </div>
            <template v-else>
              <div
                v-if="slotProps.datatable.data.is_partner_customer"
                class="tw-text-slate-500 tw-text-center"
              >
                <span v-tooltip="{ value: t('instruction.partnerCustomer') }">
                  <i class="fa-solid fa-hospital"></i>
                </span>
              </div>
              <div
                v-if="slotProps.datatable.data.is_affiliate_customer"
                class="tw-text-slate-500 tw-text-center"
              >
                <span v-tooltip="{ value: t('instruction.affiliateCustomer') }">
                  <i class="fa-solid fa-house-medical"></i>
                </span>
              </div>
            </template>
          </div>
        </template>
        <template #col(account_type)="slotProps">
          <p v-if="slotProps.datatable.data.account_type == 'minor'">{{ t('title.minor') }}</p>
          <p v-else>{{ t('title.adult') }}</p>
        </template>
        <template #action="slotProps">
          <div class="tw-flex tw-items-center tw-justify-end tw-gap-2">
            <button
              @click="viewCustomerInfo(slotProps.datatable.data.id)"
              class="c-btn-slate-light tw-px-4 tw-py-2 tw-rounded-lg tw-text-xs"
            >
              <i class="fa-solid fa-circle-info"></i>
            </button>
            <button
              :disabled="checkDisabledSelection(slotProps.datatable.data)"
              v-tooltip="
                checkDisabledSelection(slotProps.datatable.data)
                  ? t('instruction.disabledSelection', {
                      type: t(`title.${slotProps.datatable.data.account_type}`),
                    })
                  : ''
              "
              @click="
                toggleSelect(
                  slotProps.datatable.data.id,
                  slotProps.datatable.data.is_partner_customer,
                  slotProps.datatable.data.is_affiliate_customer
                )
              "
              :class="{
                'c-btn-sec-light': !checkSelected(slotProps.datatable.data.id),
                'c-btn-slate': checkSelected(slotProps.datatable.data.id),
              }"
              class="tw-px-4 tw-py-2 tw-rounded-lg tw-text-xs"
            >
              {{
                checkSelected(slotProps.datatable.data.id) ? t('common.cancel') : t('common.select')
              }}
            </button>
          </div>
        </template>
      </DataTable>
      <div class="tw-flex tw-items-center tw-justify-between tw-gap-3 tw-mt-6">
        <Button
          @click="closeDialog"
          :label="t('title.existingCustomerNotUse')"
          icon="fa-solid fa-chevron-left"
          buttonType="leftSlash"
          :disabled="!!selected"
          rounded
          class="c-btn-slate"
        />
        <Button
          @click="checkAlreadyHavePendingTestKit"
          :label="t('common.submit')"
          icon="fa-solid fa-user-check"
          buttonType="rightSlash"
          :disabled="!selected"
          rounded
          class="c-btn-pri"
        />
      </div>
    </Dialog>
    <AlreadyHavePendingTestKitDialog
      ref="alreadyHavePendingTestKit"
      @confirm="navigateNextRegistration"
    />
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed, ref, watch } from 'vue'
import axios, { AxiosError } from 'axios'
import { ValidationError } from 'joi'

import Dialog from 'primevue/dialog'
import DataTable from '@/components/DataTable.vue'
import Button from '@/components/Button.vue'
import AlreadyHavePendingTestKitDialog from './AlreadyHavePendingTestKitDialog.vue'

import { ICustomerProfile, IExistingCustomerDT } from '@/types/data'
import { getCSRFConfig } from '@/utils/auth'

import { existingCustomers as headers } from '../configs/headers.json'

const props = defineProps({
  formData: {
    type: Object as PropType<ICustomerProfile>,
    required: true,
  },
  validationError: { type: Object as PropType<ValidationError> },
})
const emit = defineEmits(['selectExisting', 'check'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

import { useToast } from '@/composables/toast'
const { showToast } = useToast()

// Account Type Sorting ----------------------------------------------------------------------

// Sort by account type, minor first for minor registration, adult first for adult registration
const accountTypeSortMode = computed(() => {
  if (route.name == 'registerNewAdult') return '-account_type'
  if (route.name == 'registerNewMinor') return 'account_type'
})

// -------------------------------------------------------------------------------------------

// Existing Customer -------------------------------------------------------------------------

const selected = ref()
const isPartnerCustomer = ref(false)
const isAffiliateCustomer = ref(false)
const isExisting = ref(false)
const requireChecking = ref(false)
const isChecked = ref(false)
const chosen = ref(false)

const existings = ref<IExistingCustomerDT[]>([])

watch(
  () => [
    props.formData.identification_card_number,
    props.formData.first_name,
    props.formData.last_name,
  ],
  () => {
    if (chosen.value) return
    requireChecking.value = true
    isChecked.value = false
  }
)

async function checkExistingCustomer() {
  emit('check')
  if (isChecked.value) return
  const body = {
    identification_card_number: props.formData.identification_card_number,
    first_name: props.formData.first_name,
    last_name: props.formData.last_name,
  }
  try {
    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Check existing customer
    const result = await axios.post('/api/customer_account/existing', body, getCSRFConfig())
    existings.value = result.data

    // Check if existing customer found
    if (!existings.value.length) return
    isExisting.value = true
  } catch (error) {
    console.error(error)
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      showToast('error', t(e.message)) // Toast the error message instead. Because the component has no container to show error message
    }
  } finally {
    setLoading(false)
    isChecked.value = true
    setTimeout(() => (requireChecking.value = false), 1500)
  }
}

// Check if customer is selected
function checkSelected(id: number) {
  return selected.value?.id === id
}

// Toggle select/unselect customer
function toggleSelect(id: number, is_partner_customer: boolean, is_affiliate_customer: boolean) {
  if (checkSelected(id)) {
    selected.value = undefined
    isPartnerCustomer.value = false
    isAffiliateCustomer.value = false
  } else {
    selected.value = existings.value.find((existing) => existing.id === id)
    isPartnerCustomer.value = is_partner_customer
    isAffiliateCustomer.value = is_affiliate_customer
  }
}

// Handle submit selected customer
function handleSelectExisting() {
  if (!selected.value) return
  if (isAffiliateCustomer.value) {
    route.meta.bypass = true
    return router.push({ name: 'registerKit', query: { ...route.query, cid: selected.value.id } })
  }
  emit('selectExisting', selected.value.id)
  chosen.value = true
}

function closeDialog() {
  chosen.value = false
  isExisting.value = false
}

// Check Pending Test Kit --------------------------------------------------------------------

const alreadyHavePendingTestKit = ref()

async function checkAlreadyHavePendingTestKit() {
  try {
    const params = { user_id: selected.value.id }
    const result = await axios.get('/api/kit/register', { params })
    // On no undergoing test kit, or is registering new parent, go to next page
    if (!result.data.has_undergoing || route.name === 'registerNewParent')
      navigateNextRegistration()
    // Otherwise, show dialog
    else alreadyHavePendingTestKit.value.visible = true
  } catch (error) {
    console.error(error)
    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      showToast('error', t(e.message))
    } else {
      showToast('error', t('error.unknown'))
    }
  }
}

// -------------------------------------------------------------------------------------------

// Check Profile Registration ----------------------------------------------------------------

async function navigateNextRegistration() {
  // Do nothing if no customer selected
  if (!selected.value) return

  /**
   * CASE: PARENT REGISTRATION
   */
  if (route.name === 'registerNewParent') {
    // Store parent profile
    await storeProfile(true)

    // On changing parent of existing minor customer
    if (route.query.cid) {
      return router.push({
        name: 'registerCustomerBasicInfo',
        params: { cid: route.query.cid as string },
        query: { ...route.query, cid: undefined, pid: selected.value.id }, // Convert cid from 'query' to params
      })
    }

    // On new minor registration and found existing account for parent
    return router.push({
      name: 'registerNewMinorBasicInfo',
      params: { pid: selected.value.id },
      query: { ...route.query },
    })
  }

  const isMinorCustomer = selected.value.parent_id != undefined

  // Store profile
  await storeProfile()

  /**
   * CASE: ADULT REGISTRATION
   */

  if (!isMinorCustomer) {
    // case: เคยลงทะเบียนกับ partner เจ้านี้ + เคยลงทะเบียนกับ aff นี้
    if (selected.value.is_partner_customer && selected.value.is_affiliate_customer) {
      return handleSelectExisting() // เข้าหน้าผูกหลอดเลย
    }

    // If customer is an unregistered customer of current partner but already has HN, go to consent types page directly
    if (selected.value.is_unregistered && selected.value.has_hn) {
      return router.push({
        name: 'consentTypes',
        query: { ...route.query, cid: selected.value.id },
      })
    }

    // case: เคยลงทะเบียนกับ partner เจ้านี้ + ยังไม่เคยลงทะเบียนกับ aff นี้
    // case: เคยลงกับ partner เจ้าอื่น ยังไม่เคยลงทะเบียนกับ partner เจ้านี้
    if (!selected.value.is_partner_customer || !selected.value.is_affiliate_customer) {
      return router.push({
        name: 'registerCustomerBasicInfo',
        params: { cid: selected.value.id },
        query: { ...route.query },
      })
    }
  }

  /**
   * CASE: MINOR REGISTRATION
   */
  if (isMinorCustomer) {
    // Is an active customer of current partner and affiliate
    // Or, customer is an unregistered customer of current partner but already has HN
    const isActiveCustomer =
      selected.value.is_partner_customer && selected.value.is_affiliate_customer
    const isUnregisteredCustomerWithHN = selected.value.is_unregistered && selected.value.has_hn
    if (isActiveCustomer || isUnregisteredCustomerWithHN) {
      return router.push({
        name: 'parentTypes',
        query: { ...route.query, cid: selected.value.id },
      })
    }

    // Otherwise
    return router.push({
      name: 'registerCustomerBasicInfo',
      params: { cid: selected.value.id },
      query: { ...route.query },
    })
  }
}

// -------------------------------------------------------------------------------------------

// View Customer Profile ---------------------------------------------------------------------

function viewCustomerInfo(cid: number) {
  const routeData = router.resolve({ name: 'viewCustomerBasicInfo', params: { cid } })
  window.open(routeData.href, '_blank')
}

// -------------------------------------------------------------------------------------------

// Selection ---------------------------------------------------------------------------------

function checkDisabledSelection(data: IExistingCustomerDT) {
  const isMinorInAdultRegistration =
    data.account_type == 'minor' &&
    ['registerNewAdult', 'registerNewParent'].includes(route.name as string)
  const isAdultInMinorRegistration =
    data.account_type == 'adult' && route.name == 'registerNewMinor'
  return isMinorInAdultRegistration || isAdultInMinorRegistration
}

// -------------------------------------------------------------------------------------------

// Store edited customer profile -------------------------------------------------------------

import { useCustomer } from '@/composables/customer'
const { convertCustomerToParentProfile } = useCustomer()

import { storedCustomer, storedParent } from '@/stores/kitRegistration'
import { getCustomerBasicInfo } from '@/stores/customer'

async function storeProfile(isParent: boolean = false) {
  // Get and store customer basic info
  const cid = selected.value.id
  const { customer } = await getCustomerBasicInfo(cid)

  // Assign to registration store depending on profile type
  if (isParent) {
    const parentProfile = JSON.parse(JSON.stringify(convertCustomerToParentProfile(customer)))
    storedCustomer.value.parent_profile = parentProfile
    storedParent.value = parentProfile
  } else {
    storedCustomer.value = JSON.parse(JSON.stringify(customer))
  }
}

// -------------------------------------------------------------------------------------------
</script>
