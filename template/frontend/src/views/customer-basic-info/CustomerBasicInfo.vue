<template>
  <div>
    <Container
      v-if="hasID(formData.id)"
      :title="parentFormData.id ? t('title.basicMinorInfo') : t('title.basicCustomerInfo')"
      bordered
    >
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <template v-for="(field, key) in formConfig">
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
            :type="formData['dob'] == '-' ? 'text' : formatType(field)"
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
    <Container v-if="parentFormData.id" :title="t('title.basicParentInfo')" bordered>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <template v-for="(field, key) in parentConfig">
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
            v-else-if="!NOT_PARENT_FORM_FIELDS.includes(key as string)"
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
      v-if="['registerCustomerBasicInfo', 'registerNewMinorBasicInfo'].includes(route.name as string)"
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
import { computed, onBeforeMount, ref } from 'vue'

import RadioButton from 'primevue/radiobutton'
import Container from '@/components/Container.vue'
import ConfirmAddExistingCustomerDialog from './components/ConfirmAddExistingCustomerDialog.vue'
import ConfirmAddExistingParent from './components/ConfirmAddExistingParent.vue'

import { CUSTOMER_PROFILE_FORM_INIT_STATE, PARENT_PROFILE_FORM_INIT_STATE } from '@/defaults'
import { hasID } from '@/utils/form'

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

import { storedCustomer, storedParent, loadRegistrationPersist } from '@/stores/kitRegistration'
import { customerStore, getCustomerBasicInfo } from '@/stores/customer'

import { useCustomer } from '@/composables/customer'
const { convertParentToCustomerProfile } = useCustomer()

const VIEWING_ROUTE_NAMES = ['viewCustomerBasicInfo']

const formData = ref<ICustomerProfile>(JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE)))
const parentFormData = ref<IParentProfile>(
  JSON.parse(JSON.stringify(PARENT_PROFILE_FORM_INIT_STATE))
)

onBeforeMount(async () => {
  // On viewing pages, load the data directly from the database
  if (VIEWING_ROUTE_NAMES.includes(route.name as string)) {
    const cid = parseInt(route.params.cid as string)
    await getCustomerBasicInfo(cid)
    formData.value = customerStore.value
    if (customerStore.value.parent_id)
      parentFormData.value = customerStore.value.parent_profile as IParentProfile
    return
  }

  // On previewing updated parent account page (routeName: 'registerCustomerBasicInfo' and have minor ID (mid)), just show the updated parent without the minor
  const isPreviewingParent = route.name === 'registerCustomerBasicInfo' && route.query.mid
  if (isPreviewingParent && storedParent.value?.id)
    return (formData.value = convertParentToCustomerProfile(storedParent.value))

  // Otherwise, assign stored data
  loadRegistrationPersist()
  formData.value = storedCustomer.value
  // Handle dob is empty
  if (!formData.value.dob) {
    formData.value.dob = '-'
    formData.value.age_at_reg = '-'
  }
  if (storedParent.value?.id) parentFormData.value = storedParent.value
  else if (formData.value.parent_id)
    parentFormData.value = formData.value.parent_profile as IParentProfile
})

// ----------------------------------------------------------------

// Form Config ----------------------------------------------------

import { adultConfig, parentConfig, minorConfig } from '../customer-info/configs/customerConfig'
import { ICustomerForm } from '@/types/form'
import { ICustomerProfile, IParentProfile } from '@/types/data'

const NOT_PARENT_FORM_FIELDS = [
  'pref_lang',
  'notify_lang',
  'weight',
  'height',
  'bmi',
  'inter_call_code',
  'mobile',
  'religion',
  'relation',
]

const formConfig = computed<ICustomerForm>(() => (parentFormData.value ? minorConfig : adultConfig))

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

async function handleConfirmDialog() {
  /**
   * For Parent Account
   */

  const pid = parseInt(
    route.name === 'registerNewMinorBasicInfo'
      ? (route.params.pid as string)
      : (route.query.pid as string)
  )
  if (pid) {
    // Not an existing parent of this minor, show confirm dialog
    if (formData.value.parent_id !== pid) return (confirmAddExistingParent.value.visible = true)
    // Otherwise, go to kit registration
    return router.push({
      name: 'registerKit',
      query: { ...route.query, cid: formData.value.id },
    })
  }

  // Initial customer permission
  await initCustomerPermission()

  /**
   * For Existing Minor
   */

  if (isMinorCustomer.value) {
    // If minor is already a customer of this affiliate, go to parentTypes
    if (isAffiliateCustomer.value)
      return router.push({
        name: 'parentTypes',
        query: { ...route.query, cid: formData.value.id },
      })
    // Otherwise, show confirm dialog
    return (confirmAddExistingCustomer.value.visible = true)
  }

  /**
   * For Existing Adult
   */

  if (!isMinorCustomer.value) {
    // If adult is already a customer of this affiliate
    // - Go to consentTypes if there's some missing consent
    // - Go to registerKit if all consents are accepted
    if (isAffiliateCustomer.value) {
      if (isActive.value && isPartnerCustomer.value)
        return router.push({
          name: 'registerKit',
          query: { ...route.query, cid: formData.value.id },
        })
      else
        return router.push({
          name: 'consentTypes',
          query: { ...route.query, cid: formData.value.id },
        })
    }
    // Otherwise, show confirm dialog
    return (confirmAddExistingCustomer.value.visible = true)
  }
}

// ----------------------------------------------------------------

// Successful Leave -----------------------------------------------

interface IEmitData {
  success: boolean
  hn: string
  cid: string
  relation: string
  from: string
}

const isActive = ref()
const isPartnerCustomer = ref()
const isAffiliateCustomer = ref()
const isMinorCustomer = ref()
const parentIsPartnerCustomer = ref()
const parentIsAffiliateCustomer = ref()

async function initCustomerPermission() {
  let params

  // On new minor account and parent has existing account, set parent_id and is_minor_customer
  // Otherwise, set customer_id and check if it's a minor account (has parent_id), or it's a parent account (has 'mid' in query)
  if (route.name === 'registerNewMinorBasicInfo' && parentFormData.value.id) {
    params = { parent_id: parentFormData.value.id, is_minor_customer: true }
    isMinorCustomer.value = true
  } else {
    params = { customer_id: formData.value.id }
    isMinorCustomer.value = !!formData.value.parent_id
  }

  // Get current customer permission
  const customerPermission = await axios.get('/api/partner-customer/is-permitted', { params })
  isPartnerCustomer.value = customerPermission.data.is_partner_customer
  isAffiliateCustomer.value = customerPermission.data.is_affiliate_customer
  isActive.value = customerPermission.data.is_active

  // On minor customer, also set the flags for parent account
  if (isMinorCustomer.value) {
    parentIsPartnerCustomer.value = customerPermission.data.parent_is_partner_customer
    parentIsAffiliateCustomer.value = customerPermission.data.parent_is_affiliate_customer
  }
}

async function handleSuccessfulLeave(data: IEmitData) {
  try {
    // Hide message
    displayMessage.value.isShown = false

    // On not emit success, do nothing
    if (!data.success) return

    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // Formatting dob and age_at_reg when it is empty
    if (formData.value.dob == '-') {
      formData.value.dob = ''
      formData.value.age_at_reg = 0
    }

    /**
     * Handle emit from ConfirmAddExistingParent dialog
     */

    // On registering a new minor account and their parent has existing account
    if (data.from === 'NewMinorExistingParent' && parentFormData.value.id) {
      // Set parential relation and create a new minor account
      formData.value.parent_id = parentFormData.value.id
      formData.value.relation = data.relation
      const result = await axios.post('/api/customer_account/info', formData.value, getCSRFConfig())

      // Check permission and consent
      await initCustomerPermission()

      // If existing parent not in this affiliate, create the affiliate <> customer relation for this parent
      if (!parentIsAffiliateCustomer.value) {
        await axios.post('/api/customer_account/info', parentFormData.value, getCSRFConfig())
      }

      // Go giving consent
      return router.push({
        name: 'consentTypes',
        query: { ...route.query, cid: result.data.id },
      })
    }

    // On changing parent account of an existing minor account with existing parent account
    if (data.from === 'MinorUpdateParent' && parentFormData.value.id) {
      // Update parential relation
      const body = {
        cid: formData.value.id,
        pid: route.query.pid,
        relation: data.relation,
      }
      await axios.post('/api/customer_account/parent', body, getCSRFConfig())

      // Check permission and consent
      await initCustomerPermission()

      // If existing parent not in this affiliate, create the affiliate <> customer relation for this parent
      if (!parentIsAffiliateCustomer.value) {
        await axios.post('/api/customer_account/info', parentFormData.value, getCSRFConfig())
      }

      // Go giving consent
      return router.push({
        name: 'consentTypes',
        query: { ...route.query, cid: formData.value.id },
      })
    }

    /**
     * Otherwise, set HN to the minor account
     */

    formData.value.hn = data.hn

    // For register an existing minor account
    if (isMinorCustomer.value) {
      // On minor account is in different affiliate, create an affiliate <> customer relation
      if (!isAffiliateCustomer.value) {
        await axios.post('/api/customer_account/info', formData.value, getCSRFConfig())
      }

      // On parent account exists and in different affiliate, create an affiliate <> customer relation
      if (parentFormData.value && !parentIsAffiliateCustomer.value) {
        await axios.post('/api/customer_account/info', parentFormData.value, getCSRFConfig())
      }

      // Store customer profile
      Object.assign(storedCustomer.value, formData.value)

      // Go to parentTypes page
      return router.push({
        name: 'parentTypes',
        query: { ...route.query, cid: formData.value.id },
      })
    }

    // For register an existing adult account
    if (!isMinorCustomer.value) {
      // On adult account is in different affiliate create an affiliate <> customer relation
      if (!isAffiliateCustomer.value) {
        await axios.post('/api/customer_account/info', formData.value, getCSRFConfig())
      }

      // If adult account is not active or not a partner customer, go to consentTypes
      if (!isActive.value || !isPartnerCustomer.value) {
        return router.push({
          name: 'consentTypes',
          query: { ...route.query, cid: formData.value.id },
        })
      }

      // Otherwise, go to kit registration
      return router.push({
        name: 'registerKit',
        query: { ...route.query, cid: formData.value.id },
      })
    }
  } catch (error) {
    console.error(error)
    displayMessage.value.severity = 'error'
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
</script>
