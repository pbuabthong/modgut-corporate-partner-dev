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
            :class="field.span"
          />
          <InputBox
            v-else-if="!['pref_lang', 'notify_lang', 'weight', 'height', 'bmi', 'inter_call_code', 'mobile', 'religion'].includes(key as string)"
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
        <template v-for="(field, key) in form">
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
            v-else-if="!['pref_lang', 'notify_lang', 'weight', 'height', 'bmi', 'inter_call_code', 'mobile', 'religion'].includes(key as string)"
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

import { useCustomer } from '@/composables/customer'
const { getCustomerInfo } = useCustomer()

const formData = ref<ICustomerProfile>(JSON.parse(JSON.stringify(CUSTOMER_PROFILE_FORM_INIT_STATE)))
const parentFormData = ref<ICustomerProfile>()
import { registrationStore, storeRegistrationPersist } from '@/stores/kit'

async function initCustomerInfo() {
  const fetchCustomerData = async (customerId: number) => {
    const params = { customer_id: customerId }
    const result = await axios.get('/api/partner-customer/info', { params })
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

  console.log('customer', formData.value)
  console.log('parent', parentFormData.value)
}

onBeforeMount(async () => {
  await initCustomerInfo()
})

// ----------------------------------------------------------------

// Form Config ----------------------------------------------------

import { adultConfig } from '../customer-info/configs/customerConfig'
import { e } from 'vitest/dist/types-3c7dbfa5.js'

const form = ref(adultConfig)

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
    confirmAddExistingParent.value.visible = true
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

  console.log('customerPermission', customerPermission.data)
}

async function handleSuccessfulLeave(data: IEmitData) {
  console.log("FROM HERE");
  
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

      // prepare data for create affiliate_customer
      formData.value.hn = data.hn

      console.log(formData.value)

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
        return router.push({
          name: 'parentTypes',
          query: {
            cid: formData.value.id,
          },
        })
        // if (!isActive.value || !isPartnerCustomer.value || !parentIsPartnerCustomer.value) {
        //   return router.push({
        //     name: 'parentTypes',
        //     query: {
        //       cid: formData.value.id,
        //       isActive: isActive.value,
        //       isPartnerCustomer: isPartnerCustomer.value,
        //       parentIsPartnerCustomer: parentIsPartnerCustomer.value,
        //       isMinorCustomer: 'true',
        //       isExistingCustomer: 'true',
        //     },
        //   })
        // }
        // return router.push({ name: 'registerKit', query: { cid: formData.value.id } })
      }

      // Minor -------------------------------------------------
      // else {
      //   const parentIsPartnerCustomer = customerPermission.data.parent_is_partner_customer
      //   const parentIsAffiliateCustomer = customerPermission.data.parent_is_affiliate_customer
      //   if (!parentIsPartnerCustomer || !parentIsAffiliateCustomer) {
      //     await axios.post('/api/customer_account/info', parentFormData.value, getCSRFConfig())
      //   }
      //   if (!isPartnerCustomer || !isAffiliateCustomer) {
      //     await axios.post('/api/customer_account/info', formData.value, getCSRFConfig())
      //   }
      //   if (!isActive || isPartnerCustomer) {
      //     return router.push({
      //       name: 'parentTypes',
      //       query: {
      //         cid: formData.value.id,
      //         isActive: isActive.value,
      //         isPartnerCustomer: isPartnerCustomer.value,
      //         parentIsPartnerCustomer: parentIsPartnerCustomer,
      //         isMinorCustomer: 'true',
      //         isExistingCustomer: 'true',
      //       },
      //     })
      //   }
      //   return router.push({ name: 'registerKit', query: { cid: formData.value.id } })
      // }

      // if (!isMinorCustomer) {
      //   // 📌 Adult : curr.partner diff.aff
      //   // 📌 Adult : diff.partner
      //   if (
      //     !customerPermission.data.is_permitted
      //   ) {
      //     formData.value.hn = data.hn
      //     await axios.post('/api/customer_account/info', formData.value, getCSRFConfig())
      //   }
      //   // 📌 Adult : curr.partner curr.aff
      //   if (
      //     customerPermission.data.is_partner_customer &&
      //     customerPermission.data.is_affiliate_customer
      //   ) {
      //     // 🟢 Consent
      //     if (customerPermission.data.is_active) {
      //       return router.push({ name: 'registerKit', query: { cid: formData.value.id } })
      //     }
      //     // 🔴 Consent
      //     else {
      //       return router.push({
      //         name: 'consentTypes',
      //         query: {
      //           cid: formData.value.id,
      //           isActive: customerPermission.data.is_active,
      //           isPermitted: customerPermission.data.is_permitted,
      //           isExistingCustomer: 'true',
      //         },
      //       })
      //     }
      //   }
      // }
      // // --------------------------------------------
      // if (isMinorCustomer) {
      //   if (!customerPermission) {

      //   }
      // }

      // // check consent and permission
      // const isMinorCustomer = formData.value.parent_id != undefined
      // if (!isMinorCustomer) {
      //   // routing to consent if not have perm/consent

      //   // 📌 Existing Adult: diff partner
      //   if (!customerPermission.data.is_partner_customer) {
      //     return router.push({
      //       name: 'consentTypes',
      //       query: {
      //         cid: formData.value.id,
      //         hn: data.hn ? data.hn : formData.value.hn,
      //         isActive: customerPermission.data.is_active,
      //         isPermitted: customerPermission.data.is_permitted,
      //         isExistingCustomer: 'true',
      //       },
      //     })
      //   }
      //   // --------------------------------------------

      //   // customer already in this partner and this affiliate, routing to registerKit
      //   if (
      //     customerPermission.data.is_partner_customer &&
      //     customerPermission.data.is_affiliate_customer
      //   ) {
      //     return router.push({ name: 'registerKit', query: { cid: formData.value.id } })
      //   }
      //   // --------------------------------------------

      //   // 📌 Existing Adult: same partner, diff affiliate
      //   else if (
      //     customerPermission.data.is_partner_customer &&
      //     !customerPermission.data.is_affiliate_customer
      //   ) {
      //     formData.value.hn = data.hn
      //     await axios.post('/api/customer_account/info', formData.value, getCSRFConfig())

      //     // 📌 Existing Adult: same partner, diff affiliate, not consent
      //     if (!customerPermission.data.is_active || !customerPermission.data.is_permitted) {
      //       return router.push({
      //         name: 'consentTypes',
      //         query: {
      //           cid: formData.value.id,
      //           hn: data.hn ? data.hn : formData.value.hn,
      //           isActive: customerPermission.data.is_active,
      //           isPermitted: customerPermission.data.is_permitted,
      //           isExistingCustomer: 'true',
      //         },
      //       })
      //     }

      //     // 📌 Existing Adult: same partner, diff affiliate, have consent
      //     return router.push({ name: 'registerKit', query: { cid: formData.value.id } })
      //   }
      //   // --------------------------------------------
      // } else if (isMinorCustomer) {
      //   // 📌 Existing Minor: same partner, diff affiliate
      //   // 📌 Existing Parent: same partner, diff affiliate
      //   storeCustomerProfile(data.hn)
      //   if (
      //     customerPermission.data.is_partner_customer &&
      //     !customerPermission.data.is_affiliate_customer
      //   ) {
      //     formData.value.hn = data.hn
      //     await axios.post('/api/customer_account/info', formData.value, getCSRFConfig())
      //   }

      //   return router.push({
      //     name: 'parentTypes',
      //     query: {
      //       cid: formData.value.id,
      //       hn: data.hn ? data.hn : formData.value.hn,
      //       isActive: customerPermission.data.is_active,
      //       isPermitted: customerPermission.data.is_permitted,
      //       isParentPermitted: customerPermission.data.is_parent_permitted,
      //       isMinorCustomer: 'true',
      //       isExistingCustomer: 'true',
      //     },
      //   })
      // }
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
// function storeCustomerProfile(hn?: string) {
//   Object.assign(registrationStore.customer, formData.value)
//   registrationStore.customer.hn = hn ? hn : formData.value.hn
//   storeRegistrationPersist()
// }
</script>
