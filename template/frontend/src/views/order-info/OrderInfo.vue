<template>
  <div>
    <Timeline :events="processes" />
    <OrderDetail />
    <KitDetail />
    <CustomerDetail>
      <template #headerRight>
        <Button
          :label="t('title.kits')"
          icon="fa-solid fa-vial"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </template>
    </CustomerDetail>
    <HealthDetail />
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'

import Timeline from '@/components/Timeline.vue'
import CustomerDetail from '@/views/customer-info/components/CustomerDetail.vue'
import HealthDetail from '@/views/customer-info/components/HealthDetail.vue'
import OrderDetail from './components/OrderDetail.vue'
import KitDetail from './components/KitDetail.vue'

import { ITimelineEvent } from '@/types'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const processes = ref<ITimelineEvent[]>([
  { title: 'status.kitRegister', subtitle: '', icon: 'fa-solid fa-id-card-clip' },
  { title: 'status.received', subtitle: '', icon: 'fa-solid fa-flask' },
  { title: 'status.sendReport2Partner', subtitle: '', icon: 'fa-solid fa-file-import' },
  { title: 'status.partnerReceivedReport', subtitle: '', icon: 'fa-solid fa-file-circle-check' },
])
</script>
