<template>
  <div>
    <div class="tw-grid tw-grid-cols-12 tw-gap-6 tw-items-end">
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
        :showClear="false"
        :disabled="isLoading"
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
    </div>
    <Tags @interact="removeSearchText" :texts="searches" :interactable="true" class="tw-my-3" />
    <div v-if="searches.length" @click="clearSearches" class="c-btn-slate-text tw-flex">
      {{ t('common.removeAll') }}
    </div>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed, ref, watch } from 'vue'

import Tags from './Tags.vue'

import { DEFAULT_LIMIT_SELECTED } from '@/defaults/filtering'
import { IFilters } from '@/types'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const props = defineProps({
  isLoading: { type: Boolean, default: false },
  searchableFields: { type: Array as PropType<string[]>, default: [] },
})
const emit = defineEmits<{ search: [search: IFilters] }>()

// Search, filter and limit ---------------------------------

const searches = ref([] as string[])
const searchText = ref('')
const limit = ref(DEFAULT_LIMIT_SELECTED)

// Emit searches and limit on searches change
const filters = computed(() => ({
  searches: searches.value,
  limit: limit.value,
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
  searches.value.length = 0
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
