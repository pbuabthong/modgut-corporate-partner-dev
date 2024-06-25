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
      :rows="rows"
      :paginator="paginator"
      paginatorTemplate="FirstPageLink PrevPageLink JumpToPageDropdown CurrentPageReport NextPageLink LastPageLink"
      :sortField="(sortable && (sortField || Object.keys(headers)[0])) || undefined"
      :sortOrder="-1"
      :scrollHeight="fullscreen ? filledHeight : 'auto'"
      scrollable
      @page="handlePageChange"
      :class="{
        'sm:p-datatable-sm sm:tw-text-sm': size === 'sm',
      }"
    >
      <template #empty>
        <div v-if="!frozenData?.length" class="tw-text-center tw-p-3 tw-text-slate-500">
          {{ emptyText || t('empty.default') }}
        </div>
      </template>
      <Column v-if="!noorder" frozen>
        <template #body="slotProps">{{ currentPageIndex * rows + slotProps.index + 1 }}</template>
      </Column>
      <Column
        v-for="(header, key) of headers"
        :field="(key as string)"
        :header="getTitle(header)"
        :sortable="header.sortable"
        :sortField="getSortOrdering(key as string)"
        :style="{ minWidth: `${96 * header.scale}px` }"
        :frozen="key === 'id'"
      >
        <template #body="slotProps">
          <slot v-if="simpleSlot" :data="slotProps.data[key]">
            {{ slotProps.data[key] }}
          </slot>
          <slot v-else :name="`col(${key})`" :datatable="slotProps">{{ slotProps.data[key] || '—' }}</slot>
        </template>
      </Column>
      <Column :key="selected" :header="actionHeader" field="id" alignFrozen="right" frozen>
        <template #body="slotProps">
          <slot name="action" :datatable="slotProps"></slot>
        </template>
      </Column>
    </DataTable>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed, ref, watch } from 'vue'

import DataTable, { DataTablePageEvent } from 'primevue/datatable'
import Column from 'primevue/column'
import LoadingScreen from './built-in/LoadingScreen.vue'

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
  rows: { type: Number, default: 10 },
  filters: { type: Object as PropType<IFilters> },
  paginator: { type: Boolean, default: true },
  noorder: { type: Boolean, default: false },
  simpleSlot: { type: Boolean, default: false },
  fullscreen: { type: Boolean, default: false },
  emptyText: { type: String, default: '' },
  // Sorting
  sortable: { type: Boolean, default: true },
  sortField: { type: String },
  sortOrdering: { type: Object as PropType<{ [key: string]: any[] }>, default: {} },
  sortKeysForValue: { type: Object as PropType<{ [key: string]: any[] }>, default: {} }, // ex. role: [{ sr: 'a', dr: 'b' }] ->  role: ['sr']
  // Loading State
  isLoading: { type: Boolean, default: false },
  actionHeader: { type: String, default: '' },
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

// Data -----------------------------

const filteredData = computed(() => {
  // Get filtered data
  const searches = props.filters?.searches
  const toggles = props.filters?.toggles

  // On search
  let filtered = props.data
  if (searches?.length) {
    filtered = props.data.filter((row) => {
      return searches.some((searchText) => {
        // Format to string and remove the object keys
        const stringified = JSON.stringify(Object.values(row)).replaceAll(/"\w+":/g, '')
        return stringified.toUpperCase().includes(searchText.toUpperCase())
      })
    })
  }

  // On toggle (If the toggle values not undefined, filter the data by toggles)
  if (toggles) {
    filtered = filtered.filter((row) =>
      Object.keys(toggles).every((key) => toggles[key] === undefined || row[key] === toggles[key])
    )
  }

  return filtered
})

// -----------------------------------------

// Sorting ---------------------------------

function getSortOrdering(key: string) {
  const hasSortOrdering = Object.keys(props.sortOrdering).includes(key)
  if (hasSortOrdering) return `$${key}`
  return key
}

function initSortOrdering() {
  const keys = Object.keys(props.sortOrdering)
  if (!keys.length) return
  // Add sorter key to each row
  keys.forEach((key) => {
    props.data.forEach((row) => {
      let value = row[key]
      if (Object.keys(props.sortKeysForValue).includes(key)) {
        value = props.sortKeysForValue[key].reduce((obj, key) => obj[key], value)
      }
      // Add sort value to the row, if sortOrdering has no length, use the value itself
      row[`$${key}`] = !props.sortOrdering[key].length
        ? value
        : props.sortOrdering[key].indexOf(value)
    })
  })
}

// Apply custom sort on data change
watch(
  () => props.data,
  () => initSortOrdering()
)

// -----------------------------------------

// Page ------------------------------------

const currentPageIndex = ref(0)

function handlePageChange(event: DataTablePageEvent) {
  currentPageIndex.value = event.page
}

// -----------------------------------------

// Height ----------------------------------

const datatable = ref()

const filledHeight = computed(() => {
  const dtElement = datatable.value
  if (!dtElement) return '100%'
  const dtVPosition = dtElement.$el.getBoundingClientRect().top
  const dtPaginatorHeight = dtElement.$el.querySelector('.p-paginator')?.clientHeight || 0
  const padding = 54 // TODO: Better way to get padding
  return `${window.innerHeight - dtVPosition - dtPaginatorHeight - padding}px`
})

// -----------------------------------------
</script>
