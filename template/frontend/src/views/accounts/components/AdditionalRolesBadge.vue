<template>
  <Badge
    v-if="roles.length > 1"
    :value="`+${roles.length - 1}`"
    class="hover:tw-bg-slate-300 tw-bg-slate-200 tw-text-inherit tw-cursor-pointer mx-1"
    @click="toggleRoleList($event)"
  />
  <Menu ref="roleList" :model="additionalRoles" :popup="true" disabled="True">
    <template #item="account">
      <div class="tw-bg-white tw-rounded-lg tw-px-2">
        <div class="hover:tw-bg-slate-200 tw-bg-slate-100 tw-my-2 tw-px-2 tw-rounded-lg">
          <div class="tw-font-bold tw-text-pri-800">
            {{ account.item.display_role }}
          </div>
          <div class="tw-text-sm">
            {{ account.item.system_role }}
          </div>
        </div>
      </div>
    </template>
  </Menu>
</template>
<script lang="ts" setup>
import { PropType, computed, ref } from 'vue'

import Badge from 'primevue/badge'
import Menu from 'primevue/menu'

import { IAccountRole } from '@/types/data'

const props = defineProps({
  roles: { type: Array as PropType<IAccountRole[]>, required: true },
})

const roleList = ref()

const additionalRoles = computed(() => props.roles.slice(1))

function toggleRoleList(event: any) {
  roleList.value.toggle(event)
}
</script>
