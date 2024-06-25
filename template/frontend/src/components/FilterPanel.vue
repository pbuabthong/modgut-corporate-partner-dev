<template>
  <div>
    <div class="tw-grid tw-grid-cols-12 tw-gap-3 tw-items-end tw-mb-3">
      <InputBox
        v-model="searchText"
        @onPressEnter="addSearchText"
        type="floatLabel"
        id="searchText"
        :placeholder="placeholder"
        :disabled="isLoading"
        class="tw-col-span-12 sm:tw-col-span-6 xl:tw-col-span-8"
      />
      <InputBox
        v-model="limit"
        type="floatLabelDropdown"
        id="limit"
        :placeholder="t('common.limit')"
        :disabled="isLoading"
        :showClear="false"
        class="tw-col-span-12 sm:tw-col-span-3 xl:tw-col-span-2"
      />
      <div class="tw-col-span-12 sm:tw-col-span-3 xl:tw-col-span-2">
        <Button
          @click="addSearchText"
          :label="t('common.search')"
          size="large"
          icon="pi pi-search"
          :disabled="isLoading"
          class="c-btn-pri c-btn-border-thick tw-w-full"
        />
      </div>
      <div class="tw-col-span-12 sm:tw-col-span-6 xl:tw-col-span-8">
        <Tags @interact="removeSearchText" :texts="searches" :interactable="true" />
        <div v-if="searches.length" @click="clearSearches" class="c-btn-slate-text tw-flex tw-my-3">
          {{ t('common.removeAll') }}
        </div>
      </div>
      <div class="tw-col-span-12 sm:tw-col-span-6 xl:tw-col-span-4 tw-flex tw-justify-end">
        <div
          v-for="{ field, label, activeValue } of togglerValues"
          class="tw-flex tw-items-center tw-gap-2"
        >
          <SwitchToggler
            @click="toggleToggler(field, activeValue)"
            :modelValue="togglerEnabled[field]"
            size="small"
          />
          <div class="tw-text-slate-500">{{ t(label) }}</div>
        </div>
      </div>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed, ref, watch } from 'vue'

import SwitchToggler from './SwitchToggler.vue'
import Tags from './Tags.vue'

import { IFilters } from '@/types'
import { DEFAULT_LIMIT_SELECTED } from '@/defaults/filtering'

interface ITogglerValue {
  field: string
  label: string
  activeValue: boolean
}

const props = defineProps({
  isLoading: { type: Boolean, default: false },
  searchableFields: { type: Array as PropType<string[]>, default: [] },
  togglerValues: { type: Array as PropType<ITogglerValue[]> },
})
const emit = defineEmits<{ search: [search: IFilters] }>()

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Search, filter and limit ---------------------------------

const searches = ref([] as string[])
const searchText = ref('')
const limit = ref(DEFAULT_LIMIT_SELECTED)

// Emit searches and limit on searches change
const filters = computed(() => ({
  searches: searches.value,
  limit: limit.value,
  toggles: togglerEnabled.value,
}))

watch(searches, () => emit('search', filters.value))
watch(limit, () => emit('search', filters.value))

// Add new search text to searches
function addSearchText() {
  if (!searchText.value) return
  if (!searches.value.includes(searchText.value)) searches.value.push(searchText.value)
  searchText.value = ''
  emit('search', filters.value)
}

// Remove search text from searches
function removeSearchText(_: string, index: number) {
  searches.value.splice(index, 1)
  emit('search', filters.value)
}

// Remove all search text from searches
function clearSearches() {
  emit('search', filters.value)
}

// ----------------------------------------------------------

// Toggler --------------------------------------------------

const togglerEnabled = ref<{ [key: string]: any }>({})

function toggleToggler(field: string, activeValue: any) {
  togglerEnabled.value[field] =
    togglerEnabled.value[field] === activeValue ? undefined : activeValue
  emit('search', filters.value)
}

// ----------------------------------------------------------

// Placeholder ----------------------------------------------

const placeholder = computed(() => {
  if (!props.searchableFields.length) return t('common.search')
  return `${t('common.searchBy')} ${props.searchableFields.join(', ')}`
})

// ----------------------------------------------------------
</script>
