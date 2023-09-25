<template>
    <TabView>
      <TabPanel v-for="i in data">
        <template #header>
          <div class="tw-flex tw-flex-col">
            <i :class="i.icon" class="tw-text-3xl tw-mb-2"></i>
            <span>{{i.label}}</span>
          </div>
        </template>
        <p>
           <!-- {{i}} -->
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
