import { expect, test } from 'vitest'
import { shallowMount } from '@vue/test-utils'
import DataTable from '@/components/DataTable.vue'

test('correctly filter the items in the table', () => {
  const wrapper = shallowMount(DataTable, {
    props: {
      data: [
        { name: 'foo', age_at_reg: 20 },
        { name: 'bar', age_at_reg: 30 },
        { name: 'baz', age_at_reg: 40 },
      ],
      headers: {
        name: { titleKey: 'Name', sortable: true, scale: 1 },
        age_at_reg: { titleKey: 'Age', sortable: true, scale: 1 },
      },
      filters: { searches: ['foo', 'bar'], limit: 10 },
    },
  })
  const vm = wrapper.vm as any
  expect(vm.filteredData).toHaveLength(2)
})
