<template>
  <TabView :activeIndex="Object.keys(tabs).indexOf(active)" @tabClick="changeTab">
    <TabPanel v-for="(tab, key) in tabs">
      <template #header>
        <div class="tw-flex tw-flex-col sm:tw-w-32 tw-max-w-[8rem] tw-text-center tw-mx-0.5">
          <i :class="tab.icon" class="fa-2x tw-mb-3"></i>
          <div class="tw-text-sm tw-font-normal">{{ t(tab.label) }}</div>
          <div
            :class="{ 'tw-bg-pri-900': active === key }"
            class="tw-h-1 tw-w-full tw-rounded-full tw-mt-2"
          ></div>
        </div>
      </template>
    </TabPanel>
  </TabView>
</template>

<script setup lang="ts">
import TabView, { TabViewClickEvent } from 'primevue/tabview'
import TabPanel from 'primevue/tabpanel'

const props = defineProps({
  tabs: { type: Object, default: {} },
  active: { type: String, default: '' },
})
const emit = defineEmits(['changeTab'])

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

function changeTab(e: TabViewClickEvent) {
  emit('changeTab', Object.keys(props.tabs)[e.index])
}
</script>
