<template>
  <div>
    <Container
      :title="
        formData.parent_id || route.name == 'registerNewMinorBasicInfo'
          ? t('title.basicMinorInfo')
          : t('title.basicCustomerInfo')
      "
      bordered
    >
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <template v-for="(field, key) in form">
          <div v-if="key === 'nationality'" :class="field.span" class="tw-my-3">
            <label>
              {{ t(field.label) }}
              <span class="tw-text-rose-500"> *</span>
            </label>
            <div class="tw-flex tw-items-center tw-gap-6">
              <div>
                <RadioButton
                  v-model="formData[field.dataKey]"
                  inputId="nation-thai"
                  name="nation"
                  value="Thai"
                  disabled
                />
                <label for="nation-thai" class="tw-mb-0 tw-ml-2">{{ t('common.thai') }}</label>
              </div>
              <div>
                <RadioButton
                  v-model="formData[field.dataKey]"
                  inputId="nation-other"
                  name="nation"
                  :value="otherNationalityValue"
                  disabled
                />
                <label for="nation-other" class="tw-mb-0 tw-ml-2">{{ t('common.other') }}</label>
              </div>
            </div>
          </div>
          <InputBox
            v-else-if="key === 'gender'"
            :modelValue="formData[field.dataKey] && t(`gender.${formData[field.dataKey]}`)"
            :id="(key as string)"
            :label="formatLabel(field)"
            :type="formatType(field)"
            disabled
            class="tw-col-span-4"
          />
          <InputBox
            v-else-if="['dob', 'age_at_reg'].includes(key as string)"
            v-model="formData[field.dataKey]"
            :id="key"
            :label="formatLabel(field)"
            :type="formatType(field)"
            :options="field.options"
            :showFilter="field.showFilter"
            :isI18n="field.isI18n"
            :lqPresent="field.lqPresent"
            :mask="field.mask"
            :required="field.required"
            disabled
            class="tw-col-span-4"
            readOnly
          />
          <InputBox
            v-else-if="!['pref_lang', 'notify_lang', 'weight', 'height', 'bmi', 'inter_call_code', 'mobile', 'religion', 'relation'].includes(key as string)"
            v-model="formData[field.dataKey]"
            :id="key"
            :label="formatLabel(field)"
            :type="formatType(field)"
            :options="field.options"
            :showFilter="field.showFilter"
            :isI18n="field.isI18n"
            :lqPresent="field.lqPresent"
            :mask="field.mask"
            :required="field.required"
            disabled
            :class="field.span"
            readOnly
          />
        </template>
      </div>
    </Container>

    <Container v-if="parentFormData" :title="t('title.basicParentInfo')" bordered>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <template v-for="(field, key) in parentForm">
          <div v-if="key === 'nationality'" :class="field.span" class="tw-my-3">
            <label>
              {{ t(field.label) }}
              <span class="tw-text-rose-500"> *</span>
            </label>
            <div class="tw-flex tw-items-center tw-gap-6">
              <div>
                <RadioButton
                  v-model="parentFormData[field.dataKey]"
                  inputId="nation-thai"
                  name="nation"
                  value="Thai"
                  disabled
                />
                <label for="nation-thai" class="tw-mb-0 tw-ml-2">{{ t('common.thai') }}</label>
              </div>
              <div>
                <RadioButton
                  v-model="parentFormData[field.dataKey]"
                  inputId="nation-other"
                  name="nation"
                  :value="otherNationalityValue"
                  disabled
                />
                <label for="nation-other" class="tw-mb-0 tw-ml-2">{{ t('common.other') }}</label>
              </div>
            </div>
          </div>
          <InputBox
            v-else-if="key === 'gender'"
            :modelValue="formData[field.dataKey] && t(`gender.${formData[field.dataKey]}`)"
            :id="(key as string)"
            :label="formatLabel(field)"
            :type="formatType(field)"
            disabled
            :class="field.span"
          />
          <InputBox
            v-else-if="key == 'relation' && formData['relation']"
            v-model="formData['relation']"
            :id="key"
            :label="formatLabel(field)"
            :type="formatType(field)"
            :options="field.options"
            :isI18n="field.isI18n"
            :lqPresent="field.lqPresent"
            disabled
            :class="field.span"
            readOnly
          />
          <InputBox
            v-else-if="!['pref_lang', 'notify_lang', 'weight', 'height', 'bmi', 'inter_call_code', 'mobile', 'religion', 'relation'].includes(key as string)"
            v-model="parentFormData[field.dataKey]"
            :id="key"
            :label="formatLabel(field)"
            :type="formatType(field)"
            :options="field.options"
            :showFilter="field.showFilter"
            :isI18n="field.isI18n"
            :lqPresent="field.lqPresent"
            :mask="field.mask"
            :required="field.required"
            disabled
            :class="field.span"
            readOnly
          />
        </template>
      </div>
    </Container>

    <div
      v-if="route.name == 'registerCustomerBasicInfo'"
      class="tw-flex tw-justify-between tw-items-center"
    >
      <Button
        buttonType="leftSlash"
        :label="t('common.previous')"
        icon="fa-solid fa-caret-left"
        rounded
        class="c-btn-slate"
        @click="router.go(-1)"
      />
      <Button
        buttonType="rightSlash"
        :label="t('common.next')"
        icon="fa-solid fa-caret-right"
        rounded
        class="c-btn-pri"
        @click="handleConfirmDialog"
      />
    </div>

    <ConfirmAddExistingCustomerDialog
      ref="confirmAddExistingCustomer"
      :customer="formData"
      @success="handleSuccessfulLeave"
    />
    <ConfirmAddExistingParent
      ref="confirmAddExistingParent"
      :customer="formData"
      :parent="parentFormData"
      @success="handleSuccessfulLeave"
    />
  </div>
</template>

<script lang="ts" setup>
import { computed, ref, onBeforeMount } from 'vue'

import RadioButton from 'primevue/radiobutton'
import Container from '@/components/Container.vue'
import ConfirmAddExistingCustomerDialog from './components/ConfirmAddExistingCustomerDialog.vue'
import ConfirmAddExistingParent from './components/ConfirmAddExistingParent.vue'

import { CUSTOMER_PROFILE_FORM_INIT_STATE } from '@/defaults'
import { ICustomerProfile } from '@/types/data'

import axios, { AxiosError } from 'axios'
import { getCSRFConfig } from '@/utils/auth'

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useLoading } from '@/composables/loading'
const { isLoading, setLoading } = useLoading(false)

import { useDisplayMessage } from '@/composables/displayMessage'
const { displayMessage } = useDisplayMessage()

import { useError } from '@/composables/error'
const { getResponseErrorMessage } = useError()

// Customer Data --------------------------------------------------

import { useCustomer } from '@/composables/customer'
const { getCustomerInfo } = useCustomer()

const formData = ref<ICustomerProfile>(JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE)))
const parentFormData = ref<ICustomerProfile>()
import { registrationStore, storeRegistrationPersist } from '@/stores/kit'

// Get customer information from API
async function initCustomerInfo() {
  if (route.name == 'registerNewMinorBasicInfo') {
    // for minor
    formData.value = registrationStore.customer
    // for parent
    const pidParam = route.params.pid
    const pidString = Array.isArray(pidParam) ? pidParam[0] : pidParam
    const pid = parseInt(pidString, 10)
    parentFormData.value = await getCustomerInfo(pid)
  } else {
    const cidParam = route.params.cid
    const cidString = Array.isArray(cidParam) ? cidParam[0] : cidParam
    const cid = parseInt(cidString, 10)
    formData.value = await getCustomerInfo(cid)
    // get parent data if is minor customer
    if (formData.value.parent_id) {
      const pid = formData.value.parent_id
      parentFormData.value = await getCustomerInfo(Number(route.query.pid) || pid)
    }
  }
  updateFormConfig()
}

onBeforeMount(async () => {
  await initCustomerInfo()
})

// ----------------------------------------------------------------

// Form Config ----------------------------------------------------

import { adultConfig, parentConfig, minorConfig } from '../customer-info/configs/customerConfig'
import { ICustomerForm } from '@/types/form'
const form = ref<ICustomerForm>()
const parentForm = ref(parentConfig)

function updateFormConfig() {
  form.value = parentFormData.value ? minorConfig : adultConfig
}

const otherNationalityValue = computed(() => {
  if (formData.value.nationality === 'Thai') return ''
  return formData.value.nationality
})

// ----------------------------------------------------------------

// Formatter ------------------------------------------------------

function formatLabel(field: any) {
  if (field.dataKey === 'identification_card_number') {
    return formData.value.nationality === 'Thai' ? t('title.citizenId') : t('title.passportNumber')
  }
  return t(field.label)
}

function formatType(field: any) {
  if (field.dataKey === 'identification_card_number') {
    return formData.value.nationality === 'Thai' ? field.type : 'text'
  }
  return field.type
}

// ----------------------------------------------------------------

// Confirm Dialog -------------------------------------------------

const confirmAddExistingCustomer = ref()
const confirmAddExistingParent = ref()

function handleConfirmDialog() {
  // Existing Parent
  if (route.name == 'registerNewMinorBasicInfo' || route.query.pid) {
    confirmAddExistingParent.value.visible = true
  }
  // for Existing Minor, Existing Adult
  else if (!route.query.pid) {
    confirmAddExistingCustomer.value.visible = true
  }
}

// ----------------------------------------------------------------

// Successful Leave -----------------------------------------------

interface IEmitData {
  success: boolean
  hn: string
  cid: string
  from: string
}

async function handleSuccessfulLeave(data: IEmitData) {
  try {
    if (!data.success) return

    displayMessage.value.isShown = false

    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // 🟢 New Customer
    // 📌 New Minor: Existing Adult
    if (data.from == 'registerNewMinorBasicInfo' && parentFormData.value) {
      const params = { parent_id: parentFormData.value.id, is_minor_customer: true }
      const customerPermission = await axios.get('/api/partner-customer/is-permitted', { params })
      return router.push({
        name: 'consentTypes',
        query: {
          cid: data.cid,
          hn: data.hn,
          isActive: customerPermission.data.is_active,
          isPermitted: customerPermission.data.is_permitted,
          isParentPermitted: customerPermission.data.is_parent_permitted,
          isMinorCustomer: 'true',
        },
      })
    }
    // --------------------------------------------

    // 🟢 Existing Customer
    else {
      const params = { customer_id: formData.value.id }
      const customerPermission = await axios.get('/api/partner-customer/is-permitted', { params })

      // check consent and permission
      const isMinorCustomer = formData.value.parent_id != undefined
      if (!isMinorCustomer) {
        // routing to consent if not have perm/consent

        // 📌 Existing Adult: diff partner
        if (!customerPermission.data.is_partner_customer) {
          return router.push({
            name: 'consentTypes',
            query: {
              cid: formData.value.id,
              hn: data.hn ? data.hn : formData.value.hn,
              isActive: customerPermission.data.is_active,
              isPermitted: customerPermission.data.is_permitted,
              isExistingCustomer: 'true',
            },
          })
        }
        // --------------------------------------------

        // customer already in this partner and this affiliate, routing to registerKit
        if (
          customerPermission.data.is_partner_customer &&
          customerPermission.data.is_affiliate_customer
        ) {
          return router.push({ name: 'registerKit', query: { cid: formData.value.id } })
        }
        // --------------------------------------------

        // 📌 Existing Adult: same partner, diff affiliate
        else if (
          customerPermission.data.is_partner_customer &&
          !customerPermission.data.is_affiliate_customer
        ) {
          formData.value.hn = data.hn
          await axios.post('/api/customer_account/info', formData.value, getCSRFConfig())

          // 📌 Existing Adult: same partner, diff affiliate, not consent
          if (!customerPermission.data.is_active || !customerPermission.data.is_permitted) {
            return router.push({
              name: 'consentTypes',
              query: {
                cid: formData.value.id,
                hn: data.hn ? data.hn : formData.value.hn,
                isActive: customerPermission.data.is_active,
                isPermitted: customerPermission.data.is_permitted,
                isExistingCustomer: 'true',
              },
            })
          }

          // 📌 Existing Adult: same partner, diff affiliate, have consent
          return router.push({ name: 'registerKit', query: { cid: formData.value.id } })
        }
        // --------------------------------------------
      } else if (isMinorCustomer) {
        // 📌 Existing Minor: same partner, diff affiliate
        // 📌 Existing Parent: same partner, diff affiliate
        storeCustomerProfile(data.hn)
        if (
          customerPermission.data.is_partner_customer &&
          !customerPermission.data.is_affiliate_customer
        ) {
          formData.value.hn = data.hn
          await axios.post('/api/customer_account/info', formData.value, getCSRFConfig())
        }

        return router.push({
          name: 'parentTypes',
          query: {
            cid: formData.value.id,
            hn: data.hn ? data.hn : formData.value.hn,
            isActive: customerPermission.data.is_active,
            isPermitted: customerPermission.data.is_permitted,
            isParentPermitted: customerPermission.data.is_parent_permitted,
            isMinorCustomer: 'true',
            isExistingCustomer: 'true',
          },
        })
      }
    }
  } catch (error) {
    displayMessage.value.severity = 'error'
    console.error(error)

    if (error instanceof AxiosError) {
      const e = getResponseErrorMessage(error)
      displayMessage.value.message = e.message
    } else {
      displayMessage.value.message = t('error.unknown')
    }

    displayMessage.value.isShown = true
  } finally {
    setLoading(false)
  }
}

// Store customer profile
function storeCustomerProfile(hn?: string) {
  Object.assign(registrationStore.customer, formData.value)
  registrationStore.customer.hn = hn ? hn : formData.value.hn
  storeRegistrationPersist()
}
</script>
