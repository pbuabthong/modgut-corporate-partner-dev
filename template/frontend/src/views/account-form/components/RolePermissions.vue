<template>
  <Accordion :activeIndex="Object.keys(rolePermissions).length>1?1:0" v-if="Object.keys(rolePermissions).length" class="tw-my-6">
    <AccordionTab :header="t('permission.permission')">
      <div
        v-for="(permissions, systemRole, roleIndex) in rolePermissions"
        :class="{ 'tw-pt-6 tw-mt-6': roleIndex, 'tw-border-t': roleIndex }"
      >
        <div class="tw-font-bold tw-mb-3">{{ systemRole }}</div>
        <li
          v-for="(permission, index) in permissions"
          class="tw-text-slate-500 tw-text-sm"
          :class="{ 'tw-pt-3': index }"
        >
          {{ t(permission.label) }}
          <b v-if="typeof permission.permission == 'string'">{{ t(permission.permission) }}</b>
        </li>
      </div>
    </AccordionTab>
  </Accordion>
</template>
<script lang="ts" setup>
import { PropType, computed } from 'vue'

import { IAccountRole, IRolePermission } from '@/types/data'
import { tableData } from '@/views/setting/configs/roleConfig'

import Accordion from 'primevue/accordion'
import AccordionTab from 'primevue/accordiontab'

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
