<template>
  <div>
    <Timeline :events="processes" :currentIndex="2" />
    <OrderDetail />
    <KitDetail />
    <CustomerDetail />
    <HealthDetail />
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import OrderDetail from './components/OrderDetail.vue'
import KitDetail from './components/KitDetail.vue'
import CustomerDetail from './components/CustomerDetail.vue'
import HealthDetail from './components/HealthDetail.vue'
import Timeline from '@/components/Timeline.vue'

import { ITimelineEvent } from '@/types'

const processes = ref<ITimelineEvent[]>([
  { title: 'status.kitRegister', subtitle: '2/11/2078', icon: 'fa-solid fa-id-card-clip' },
  { title: 'status.received', subtitle: '1/10/2121', icon: 'fa-solid fa-flask' },
  { title: 'status.sendReport2Partner', subtitle: '9/27/2031', icon: 'fa-solid fa-file-import' },
  { title: 'status.partnerReceivedReport', subtitle: '4/2/2082', icon: 'fa-solid fa-file-circle-check' },
])
</script>
