<template>
  <div>
    <DataTable
      ref="datatable"
      :value="data"
      :paginator="paginator"
      :rows="10"
      scrollable
      :class="{ 'p-datatable-sm tw-text-sm': size === 'sm' }"
    >
      <Column
        v-for="(header, key) of headers"
        :field="(key as string)"
        :header="getTitle(header)"
        :sortable="header.sortable"
        :style="{ minWidth: `${6 * header.scale}rem` }"
      >
        <template #body="slotProps">
          <slot :name="key" :datatable="slotProps">{{ slotProps.data[key] }}</slot>
        </template>
      </Column>
      <Column field="id" alignFrozen="right" frozen>
        <template #body="slotProps">
          <slot name="action" :datatable="slotProps"></slot>
        </template>
      </Column>
    </DataTable>
  </div>
</template>
<script lang="ts" setup>
import { PropType } from 'vue'
import DataTable from 'primevue/datatable'
import Column from 'primevue/column'

interface IHeaders {
  [key: string]: {
    title?: { th: string; en: string }
    titleKey?: string
    sortable: boolean
    scale: number
  }
}

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

defineProps({
  // {a:1, b:2, c:z, ...}
  data: { type: Array as PropType<{ [key: string]: any }[]>, required: true },
  // {a: 'A', b: 'B', c: 'C', ...}
  headers: { type: Object as PropType<IHeaders>, required: true },
  size: { type: String as PropType<'sm' | 'lg'>, default: '' },
  paginator: { type: Boolean, default: true },
})

function getTitle(header: IHeaders[keyof IHeaders]) {
  if (header.titleKey) return t(header.titleKey)
  if (header.title) return t('template', header.title)
  return ''
}
</script>
