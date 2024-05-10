<template>
  <div
    class="tw-cursor-pointer xl:tw-w-10/12 tw-w-full"
    @click="router.push({ name: 'account', params: { id: siteAdmin?.id } })"
  >
    <div
      class="tw-bg-sec-100/75 hover:tw-bg-sec-100 tw-flex tw-items-center tw-justify-between tw-align-middle tw-py-3 tw-px-4 tw-rounded-lg"
    >
      <div class="tw-flex tw-flex-col tw-gap-1 tw-w-10/12">
        <span class="tw-font-medium tw-truncate">{{ fullName }}</span>
        <span class="tw-text-xs tw-text-slate-600 tw-truncate tw-w-11/12">{{
          siteAdmin?.email
        }}</span>
      </div>
      <i class="fa-solid fa-circle-play fa-lg tw-text-pri-900"></i>
    </div>
  </div>
</template>

<script lang="ts" setup>
import { ref } from 'vue'
import axios from 'axios'

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

// Get Site Admin
import { getFullname } from '@/utils/profile'
import { IAccount } from '@/types/data'

const fullName = ref('')
const siteAdmin = ref<IAccount>()

async function getSiteAdmin() {
  //TODO: get role id from backend
  const params = { role_id: 6, affiliate_id: route.params.id }
  try {
    const result = await axios.get('/api/staff_account/list', { params })
    siteAdmin.value = { ...result.data[0] }
    fullName.value = getFullname(result.data[0])
  } catch (error) {}
}
getSiteAdmin()

// -----------------------------------------------------
</script>
