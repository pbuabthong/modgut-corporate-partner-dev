import { reactive } from 'vue'
import { IAccountAuthStore } from '@/types/data'
import { ACCOUNT_AUTH_STORE_INIT_STATE } from '@/assets/default'

export const accountAuthStore: IAccountAuthStore = reactive({
  ...ACCOUNT_AUTH_STORE_INIT_STATE,
})

export function cleanAccountAuthStore() {
  Object.assign(accountAuthStore, ACCOUNT_AUTH_STORE_INIT_STATE)
}
