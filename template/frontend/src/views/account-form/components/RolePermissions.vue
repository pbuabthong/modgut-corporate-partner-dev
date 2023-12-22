<template>
  <div
    v-if="Object.keys(rolePermissions).length"
    class="tw-my-6 tw-bg-slate-50 tw-rounded-lg tw-align-middle tw-p-6"
  >
    <div
      v-for="(permissions, systemRole, roleIndex) in rolePermissions"
      :class="{ 'tw-pt-6 tw-mt-6': roleIndex, 'tw-border-t': roleIndex }"
    >
      <div class="tw-font-medium tw-mb-3">{{ systemRole }}</div>
      <li
        v-for="(permission, index) in permissions"
        class="tw-text-slate-500"
        :class="{ 'tw-pt-1': index }"
      >
        {{ t(permission.label) }}
        <b v-if="typeof permission.permission == 'string'">{{ t(permission.permission) }}</b>
      </li>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed } from 'vue'

import { IAccountRole, IRolePermission } from '@/types/data'
import { tableData } from '@/views/setting/configs/roleConfig'

const props = defineProps({
  roles: { type: Object as PropType<IAccountRole[]>, default: [] },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const allPermissions = JSON.parse(JSON.stringify(tableData))
allPermissions.shift()

const rolePermissions = computed<{ [key: string]: IRolePermission[] }>({
  get: () => {
    const computedRolePermissions: { [key: string]: IRolePermission[] } = {}
    props.roles.forEach((role) => {
      const systemRole = role.system_role
      const permissions: IRolePermission[] = allPermissions
        .map((permission: { [key: string]: any }) => {
          return { label: permission.label, permission: permission[systemRole] }
        })
        .filter((permission: IRolePermission) => permission.permission)
      computedRolePermissions[systemRole] = permissions
    })
    return computedRolePermissions
  },
  set: (_) => {},
})
</script>
