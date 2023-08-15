<template>
  <div>
    <DataTable :value="data" :paginator="paginator" :rows="10" :class="{ 'p-datatable-sm tw-text-sm': size === 'sm' }">
      <Column
        v-for="(header, key) of headers"
        :field="(key as string)"
        :header="header.title"
        :sortable="header.sortable"
      >
        <template #body="slotProps">
          <slot :name="key" :meta="slotProps">{{ slotProps.data[key] }}</slot>
        </template>
      </Column>
      <Column field="id">
        <template #body="slotProps">
          <slot name="action" :meta="slotProps"></slot>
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
    title: string
    sortable: boolean
  }
}

defineProps({
  // {a:1, b:2, c:z, ...}
  data: { type: Array as PropType<{ [key: string]: any }[]>, required: true },
  // {a: 'A', b: 'B', c: 'C', ...}
  headers: { type: Object as PropType<IHeaders>, required: true },
  size: { type: String as PropType<'sm' | 'lg'>, default: '' },
  paginator: { type: Boolean, default: true }
})
</script>
