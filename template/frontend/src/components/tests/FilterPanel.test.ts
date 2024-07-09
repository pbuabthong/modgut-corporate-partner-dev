import { expect, test } from 'vitest'
import { shallowMount } from '@vue/test-utils'
import FilterPanel from '@/components/FilterPanel.vue'

test('add search text to searches list', () => {
  const wrapper = shallowMount(FilterPanel)
  const vm = wrapper.vm as any
  vm.searchText = 'input'
  vm.addSearchText()
  expect(vm.searches).toContain('input')
})
test('add existed search text to searches list', () => {
  const wrapper = shallowMount(FilterPanel)
  const vm = wrapper.vm as any
  vm.searchText = 'input'
  vm.addSearchText()
  vm.searchText = 'input'
  vm.addSearchText()
  expect(vm.searches).toContain('input')
})
test('remove text from searches list', () => {
  const wrapper = shallowMount(FilterPanel)
  const vm = wrapper.vm as any
  vm.searchText = 'input'
  vm.addSearchText()
  vm.removeSearchText('input')
  expect(vm.searches).not.toContain('input')
  expect(vm.searches).toHaveLength(0)
})
test('remove all texts from searches list', () => {
  const wrapper = shallowMount(FilterPanel)
  const vm = wrapper.vm as any
  vm.searchText = 'inputA'
  vm.addSearchText()
  vm.searchText = 'inputB'
  vm.addSearchText()
  vm.clearSearches()
  expect(vm.searches).toHaveLength(0)
})
