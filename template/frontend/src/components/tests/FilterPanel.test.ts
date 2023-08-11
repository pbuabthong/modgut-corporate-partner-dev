import { describe, expect, test } from 'vitest'
import { shallowMount } from '@vue/test-utils'
import FilterPanel from '@/components/FilterPanel.vue'

test('add search text to searches list', () => {
  const wrapper = shallowMount(FilterPanel)
  wrapper.vm.searchText = 'input'
  wrapper.vm.addSearchText()
  expect(wrapper.vm.searches).toContain('input')
})
test('add existed search text to searches list', () => {
  const wrapper = shallowMount(FilterPanel)
  wrapper.vm.searchText = 'input'
  wrapper.vm.addSearchText()
  wrapper.vm.searchText = 'input'
  wrapper.vm.addSearchText()
  expect(wrapper.vm.searches).toContain('input')
})
test('remove text from searches list', () => {
  const wrapper = shallowMount(FilterPanel)
  wrapper.vm.searchText = 'input'
  wrapper.vm.addSearchText()
  wrapper.vm.removeSearchText('input')
  expect(wrapper.vm.searches).not.toContain('input')
  expect(wrapper.vm.searches).toHaveLength(0)
})
test('remove all texts from searches list', () => {
  const wrapper = shallowMount(FilterPanel)
  wrapper.vm.searchText = 'inputA'
  wrapper.vm.addSearchText()
  wrapper.vm.searchText = 'inputB'
  wrapper.vm.addSearchText()
  wrapper.vm.removeAllSearchTexts()
  expect(wrapper.vm.searches).toHaveLength(0)
})
