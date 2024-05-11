<template>
  <div
    class="tw-cursor-pointer xl:tw-w-10/12 tw-w-full"
    @click="router.push({ name: 'account', params: { id: data?.id } })"
  >
    <div
      class="tw-bg-sec-100/75 hover:tw-bg-sec-100 tw-flex tw-items-center tw-justify-between tw-align-middle tw-py-3 tw-px-4 tw-rounded-lg"
    >
      <div class="tw-flex tw-flex-col tw-gap-1 tw-w-10/12">
        <span class="tw-font-medium tw-truncate">{{ fullName }}</span>
        <span class="tw-text-xs tw-text-slate-600 tw-truncate tw-w-11/12">{{
          data?.email
        }}</span>
      </div>
      <i class="fa-solid fa-circle-play fa-lg tw-text-pri-900"></i>
    </div>
  </div>
</template>

<script lang="ts" setup>
import { IAccount } from '@/types/data';
import { PropType, ref } from 'vue';

import { useRouter } from 'vue-router'
const router = useRouter()

const props = defineProps({
  data: { type:Object as PropType<IAccount>}
})

const fullName = ref('')
console.log(props.data)
// import { getFullname } from '@/utils/profile'
// fullName.value = getFullname(props.data)

</script>
