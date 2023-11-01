<template>
  <div>
    <LoadingScreen v-if="isLoading" />
    <DataTable
      v-else
      ref="datatable"
      :value="filteredData"
      :frozenValue="frozenData"
      :selection="selected"
      :dataKey="dataKey"
      :rows="10"
      :paginator="paginator"
      scrollable
      :class="{ 'sm:p-datatable-sm sm:tw-text-sm p-datatable-lg tw-text-lg': size === 'sm' }"
    >
      <template #empty>
        <div class="tw-text-center tw-p-3 tw-text-slate-500">
          {{ emptyText || t('empty.default') }}
        </div>
      </template>
      <Column v-if="!noorder" :header="t('common.ordering')">
        <template #body="slotProps">{{ slotProps.index + 1 }}</template>
      </Column>
      <Column
        v-for="(header, key) of headers"
        :field="(key as string)"
        :header="getTitle(header)"
        :sortable="header.sortable"
        :style="{ minWidth: `${96 * header.scale}px` }"
      >
        <template #body="slotProps">
          <slot v-if="slotProps.data[key]===true" :name="`col(${key})`" :datatable="slotProps"><i class="fa-solid fa-circle-check tw-text-xl" style="color: #33b457"></i></slot>
          <slot v-else-if="slotProps.data[key]===false" :name="`col(${key})`" :datatable="slotProps"><i class="fa-solid fa-circle-xmark tw-text-xl" style="color: #a7abb7;"></i></slot>
          <slot v-else-if="typeof slotProps.data[key] === 'object'">
            <DisplayRoleTag :displayRoleList="slotProps.data[key]"></DisplayRoleTag>
          </slot>
          <slot v-else :name="`col(${key})`" :datatable="slotProps">{{ slotProps.data[key] }}</slot>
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
import { PropType, computed } from 'vue'

import DataTable from 'primevue/datatable'
import Column from 'primevue/column'
import LoadingScreen from './built-in/LoadingScreen.vue'
import DisplayRoleTag from '@/components/DisplayRoleTag.vue'
import { IFilters } from '@/types'

interface IHeaders {
  [key: string]: {
    title?: { th: string; en: string }
    titleKey?: string
    sortable: boolean
    scale: number
  }
}

const props = defineProps({
  // {a:1, b:2, c:z, ...}
  data: { type: Array as PropType<{ [key: string]: any }[]>, required: true },
  frozenData: { type: Array as PropType<{ [key: string]: any }[]> },
  // {a: {}, b: {}, c: {}, ...}
  headers: { type: Object as PropType<IHeaders>, required: true },
  // Selecting
  selected: { type: Object as PropType<any | null>, default: null },
  selectable: { type: Boolean, default: false },
  dataKey: { type: String, default: 'id' },
  size: { type: String as PropType<'sm' | 'lg'>, default: '' },
  filters: { type: Object as PropType<IFilters> },
  paginator: { type: Boolean, default: true },
  noorder: { type: Boolean, default: false },
  emptyText: { type: String, default: '' },
  // Loading State
  isLoading: { type: Boolean, default: false },
})
defineEmits(['update:selected'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Get title from header config
function getTitle(header: IHeaders[keyof IHeaders]) {
  if (header.titleKey) return t(header.titleKey)
  if (header.title) return t('template', header.title)
  return ''
}

// Filter the data by filters
const filteredData = computed(() => {
  const searches = props.filters?.searches
  if (!searches?.length) return props.data
  return props.data.filter((row) =>
    searches.some((searchText) =>
      Object.values(row).join(',').toUpperCase().includes(searchText.toUpperCase())
    )
  )
})
</script>
