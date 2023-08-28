import { expect, test } from 'vitest'
import { shallowMount } from '@vue/test-utils'
import DataTable from '@/components/DataTable.vue'

test('correctly filter the items in the table', () => {
  const wrapper = shallowMount(DataTable, {
    props: {
      data: [
        { name: 'foo', age: 20 },
        { name: 'bar', age: 30 },
        { name: 'baz', age: 40 },
      ],
      headers: {
        name: { titleKey: 'Name', sortable: true, scale: 1 },
        age: { titleKey: 'Age', sortable: true, scale: 1 },
      },
      filters: { searches: ['foo', 'bar'], limit: 10 },
    },
  })
  const vm = wrapper.vm as any
  expect(vm.filteredData).toHaveLength(2)
})
