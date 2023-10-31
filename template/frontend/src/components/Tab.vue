<template>
    <TabView>
      <TabPanel v-for="(i, key) in data">
        <template #header>
          <div class="tw-flex tw-flex-col sm:tw-w-auto tw-w-[7rem]">
            <i :class="i.icon" class="tw-text-3xl tw-mb-3 tw-text-center"></i>
            <span class="tw-text-center sm:tw-text-lg tw-text-sm">{{i.label}}</span>
          </div>
        </template>
        <p>
          <slot name="role" v-if="key=='role'"></slot>
          <slot name="website" v-else-if="key=='website'"></slot>
        </p>
      </TabPanel>
    </TabView>
</template>

<script setup lang="ts">
import TabView from 'primevue/tabview'
import TabPanel from 'primevue/tabpanel'

defineProps({
    data : {type: Object, default: {}}
})
</script>
