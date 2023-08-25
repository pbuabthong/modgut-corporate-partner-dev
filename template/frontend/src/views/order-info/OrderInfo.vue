<template>
  <div>
    <Timeline :events="processes" />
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
  { title: 'status.kitRegister', subtitle: '', icon: 'fa-solid fa-id-card-clip' },
  { title: 'status.received', subtitle: '', icon: 'fa-solid fa-flask' },
  { title: 'status.sendReport2Partner', subtitle: '', icon: 'fa-solid fa-file-import' },
  { title: 'status.partnerReceivedReport', subtitle: '', icon: 'fa-solid fa-file-circle-check' },
])
</script>
