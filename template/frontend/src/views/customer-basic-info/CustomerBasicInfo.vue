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
      v-if="route.name == 'registerCustomerBasicInfo' || route.name == 'registerNewMinorBasicInfo'"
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

const formData = ref<ICustomerProfile>(JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE)))
const parentFormData = ref<ICustomerProfile>()
import { registrationStore, storeRegistrationPersist } from '@/stores/kit'

async function initCustomerInfo() {
  const fetchCustomerData = async (customerId: number) => {
    const params = { customer_id: customerId }
    const result = await axios.get('/api/customer_account/basic-info', { params })
    return result.data
  }

  const parseRouteParam = (param: string | string[]) => {
    const paramString = Array.isArray(param) ? param[0] : param
    return parseInt(paramString, 10)
  }

  if (route.name === 'registerNewMinorBasicInfo') {
    // for minor
    formData.value = registrationStore.customer
    // for parent
    const pid = parseRouteParam(route.params.pid)
    parentFormData.value = await fetchCustomerData(pid)
  } else {
    const cid = parseRouteParam(route.params.cid)
    formData.value = await fetchCustomerData(cid)

    // get parent data if customer is minor
    if (formData.value.parent_id) {
      const pid = Number(route.query.pid) || formData.value.parent_id
      parentFormData.value = await fetchCustomerData(pid)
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

async function handleConfirmDialog() {
  // Existing Parent
  if (route.name == 'registerNewMinorBasicInfo' || route.query.pid) {
    if (formData.value.parent_id === Number(route.query.pid)) {
      router.push({
        name: 'registerKit',
        query: { cid: formData.value.id },
      })
    } else {
      confirmAddExistingParent.value.visible = true
    }
  }
  // for Existing Minor, Existing Adult
  else {
    await initCustomerPermission()
    // Adult
    if (!isMinorCustomer.value) {
      if (isAffiliateCustomer.value) {
        if (!isActive.value || !isPartnerCustomer.value) {
          return router.push({
            name: 'consentTypes',
            query: {
              cid: formData.value.id,
            },
          })
        } else if (isActive.value && isPartnerCustomer.value) {
          return router.push({
            name: 'registerKit',
            query: { cid: formData.value.id },
          })
        }
      } else {
        confirmAddExistingCustomer.value.visible = true
      }
    }
    // Minor
    else {
      if (isAffiliateCustomer.value) {
        return router.push({
          name: 'parentTypes',
          query: {
            cid: formData.value.id,
          },
        })
      } else {
        confirmAddExistingCustomer.value.visible = true
      }
    }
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
  // New Minor // Existing Parent
  if (route.name == 'registerNewMinorBasicInfo' && parentFormData.value) {
    params = { parent_id: parentFormData.value.id, is_minor_customer: true }
    isMinorCustomer.value = true
  }
  // Other
  else {
    params = { customer_id: formData.value.id }
    isMinorCustomer.value = formData.value.parent_id != undefined
  }

  const customerPermission = await axios.get('/api/partner-customer/is-permitted', { params })
  isPartnerCustomer.value = customerPermission.data.is_partner_customer
  isAffiliateCustomer.value = customerPermission.data.is_affiliate_customer
  isActive.value = customerPermission.data.is_active

  if (isMinorCustomer.value) {
    parentIsPartnerCustomer.value = customerPermission.data.parent_is_partner_customer
    parentIsAffiliateCustomer.value = customerPermission.data.parent_is_affiliate_customer
  }
}

async function handleSuccessfulLeave(data: IEmitData) {
  try {
    if (!data.success) return

    displayMessage.value.isShown = false

    // Prevent multiple submission
    if (isLoading.value) return
    setLoading(true)

    // trigger emit from dialog ConfirmAddExistingParent
    if (data.from == 'NewMinorExistingParent' && parentFormData.value) {
      // create New Minor
      formData.value.parent_id = parentFormData.value.id
      formData.value.relation = data.relation
      const result = await axios.post('/api/customer_account/info', formData.value, getCSRFConfig())

      // check perm and consent
      await initCustomerPermission()

      // if Existing Parent not in this Affiliate, create it
      if (!parentIsAffiliateCustomer.value) {
        await axios.post('/api/customer_account/info', parentFormData.value, getCSRFConfig())
      }

      // go to parentTypes
      return router.push({
        name: 'parentTypes',
        query: {
          cid: result.data.id,
        },
      })
    }

    // trigger emit from dialog ConfirmAddExistingParent
    else if (data.from == 'MinorUpdateParent' && parentFormData.value) {
      // update Parent
      const body = {
        cid: formData.value.id,
        pid: route.query.pid,
        relation: data.relation,
      }
      await axios.put('/api/customer_account/parent', body, getCSRFConfig())

      // check perm and consent
      await initCustomerPermission()

      // if Existing Parent not in this Affiliate, create it
      if (!parentIsAffiliateCustomer.value) {
        await axios.post('/api/customer_account/info', parentFormData.value, getCSRFConfig())
      }

      // go to parentTypes
      return router.push({
        name: 'parentTypes',
        query: {
          cid: formData.value.id,
        },
      })
    } else {
      // check perm and consent
      formData.value.hn = data.hn

      // Adult -------------------------------------------------
      if (!isMinorCustomer.value) {
        // curr.partner diff.aff || diff.partner
        if ((isPartnerCustomer.value && !isAffiliateCustomer.value) || !isPartnerCustomer.value) {
          await axios.post('/api/customer_account/info', formData.value, getCSRFConfig())
        }
        if (!isActive.value || !isPartnerCustomer.value) {
          return router.push({
            name: 'consentTypes',
            query: {
              cid: formData.value.id,
            },
          })
        }
        return router.push({ name: 'registerKit', query: { cid: formData.value.id } })
      }

      // Minor -------------------------------------------------
      else {
        // curr.partner diff.aff || diff.partner
        if ((isPartnerCustomer.value && !isAffiliateCustomer.value) || !isPartnerCustomer.value) {
          await axios.post('/api/customer_account/info', formData.value, getCSRFConfig())
        }
        // Parent ----------------------------------------------
        // curr.partner diff.aff || diff.partner
        if (
          (parentIsPartnerCustomer.value && !parentIsAffiliateCustomer.value) ||
          !parentIsPartnerCustomer.value
        ) {
          if (parentFormData.value) {
            await axios.post('/api/customer_account/info', parentFormData.value, getCSRFConfig())
          }
        }

        // Store customer profile
        Object.assign(registrationStore.customer, formData.value)
        storeRegistrationPersist()

        return router.push({
          name: 'parentTypes',
          query: {
            cid: formData.value.id,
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
</script>
