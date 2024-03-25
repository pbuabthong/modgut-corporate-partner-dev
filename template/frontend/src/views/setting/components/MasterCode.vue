<template>
  <Container :title="t('title.masterCodeInfo')" icon="fa fa-building">
    <template #default>
      <DataTable :data="partnerInfo.accepted_test_kits" paginator :headers="headers" noorder>
      <template #col(business)="slotProps">
        {{ slotProps.datatable.data.business }}
      </template>
      <template #col(distributor)="slotProps">
        {{ slotProps.datatable.data.distributor }}
      </template>
      <template #col(packages)="slotProps">
        <Tags :texts="slotProps.datatable.data.packages" />
      </template>
    </DataTable>
    </template>
  </Container>
</template>
<script lang="ts" setup>
import { PropType } from 'vue'
import DataTable from '@/components/DataTable.vue'
import Container from '@/components/Container.vue'
import Tags from '@/components/Tags.vue'
import { headers } from '../configs/masterCodeConfig.ts'
import { IPartner } from '@/types/data'
import { PARTNER_INFO_INIT_STATE } from '@/defaults/partner'

defineProps({
  partnerInfo: {
    type: Object as PropType<IPartner>,
    required: true,
    default: { ...PARTNER_INFO_INIT_STATE },
  }
})
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

</script>
