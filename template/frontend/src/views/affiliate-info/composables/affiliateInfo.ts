import { ref } from 'vue'
import axios from 'axios'

import { useAffiliate } from '@/composables/affiliate'
import { useAccount } from '@/composables/account'

import {
  ACCOUNT_FORM_INIT_STATE,
  AFFILIATE_FORM_INIT_STATE,
  AFFILIATE_TYPE_CHOICES,
  DEFAULT_FILTERS_ALL,
  MAXIMUM_ACCOUNTS_INIT_STATE,
} from '@/defaults'
import { IAffiliateForm } from '@/types/form'
import { IAccount, IAccountDT, IAffiliate, IMaximumAccounts } from '@/types/data'
import { ROLE_IDS } from '@/modules/role'

export function useAffiliateInfo() {
  const config = {
    name_en: {
      dataKey: 'name_en',
      label: 'title.affiliateNameEN',
      caseConverter: 'apa',
      required: true,
      span: 'sm:tw-col-span-6 tw-col-span-12',
    },
    name_th: {
      dataKey: 'name_th',
      label: 'title.affiliateNameTHOptional',
      required: false,
      span: 'sm:tw-col-span-6 tw-col-span-12',
    },
    location: {
      dataKey: 'location',
      label: 'title.affiliateLocation',
      span: 'sm:tw-col-span-4 tw-col-span-12',
    },
    type: {
      dataKey: 'type',
      label: 'title.type',
      type: 'dropdown',
      options: AFFILIATE_TYPE_CHOICES,
      isI18n: true,
      required: true,
      span: 'sm:tw-col-span-4 tw-col-span-12',
    },
    primary_email: {
      dataKey: 'primary_email',
      label: 'title.email',
      helpText: 'instruction.affiliateEmailForContact',
      required: true,
      span: 'sm:tw-col-span-4 tw-col-span-12',
    },
  } as IAffiliateForm

  const { getAffiliateInfo } = useAffiliate()
  const { getRoleMaximumAccounts, getAccountList, insertAccountDT } = useAccount()

  const affiliate = ref<IAffiliate>({ ...AFFILIATE_FORM_INIT_STATE })
  const siteAdmin = ref<IAccount>({ ...ACCOUNT_FORM_INIT_STATE })

  const accountTable = ref<IAccountDT[]>([])
  const maximumAccounts = ref<IMaximumAccounts>({...MAXIMUM_ACCOUNTS_INIT_STATE})
  const availableAccounts = ref<IMaximumAccounts>({...MAXIMUM_ACCOUNTS_INIT_STATE})

  async function getSiteAdmin(affiliateId: string) {
    const params = { role_id: ROLE_IDS['Site Admin'], affiliate_id: affiliateId }
    const result = await axios.get('/api/staff_account/list', { params })
    if (!result.data.length) return { ...ACCOUNT_FORM_INIT_STATE }
    return result.data[0] as IAccount
  }

  async function loadAffiliateInfo(affiliateId: string) {
    affiliate.value = await getAffiliateInfo(affiliateId)
    siteAdmin.value = await getSiteAdmin(affiliateId)
    // Get maximum accounts for each role
    const maximumAvailableAccounts = await getRoleMaximumAccounts(affiliateId)
    maximumAccounts.value = maximumAvailableAccounts.role_limits
    availableAccounts.value = maximumAvailableAccounts.role_availables
    // Load list of accounts in the affiliate
    const accounts = await getAccountList(DEFAULT_FILTERS_ALL, affiliateId)
    accountTable.value = insertAccountDT(accounts)
  }

  return {
    config,
    affiliate,
    siteAdmin,
    accountTable,
    maximumAccounts,
    availableAccounts,
    loadAffiliateInfo,
    getSiteAdmin,
  }
}
