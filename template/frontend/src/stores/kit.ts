import { reactive } from 'vue'
import {
  CUSTOMER_PROFILE_FORM_INITIATE_STATE,
  TEST_KIT_REGISTRATION_INITIATE_STATE,
} from '@/assets/default'
import { ITestKitRegistrationStore } from '@/types/data'

export const testKitRegistrationStore: ITestKitRegistrationStore = reactive({
  registration: { ...TEST_KIT_REGISTRATION_INITIATE_STATE },
  customer: { ...CUSTOMER_PROFILE_FORM_INITIATE_STATE },
})
