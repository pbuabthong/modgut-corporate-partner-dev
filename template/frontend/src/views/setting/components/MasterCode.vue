<template>
  <Container :title="t('title.masterCodeInfo')" icon="fa fa-building">
    <template #[datatableSlot]>
      <DataTable :data="partnerInfo.accepted_test_kits" :frozenData="newMasterCodesDT" paginator :headers="headers" noorder>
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
import { PropType, computed, ref } from 'vue'
import DataTable from '@/components/DataTable.vue'
import Container from '@/components/Container.vue'
import Tags from '@/components/Tags.vue'
import { headers } from '../configs/masterCodeConfig.ts'
import { IPartner, IMasterCode } from '@/types/data'
import { PARTNER_INFO_INIT_STATE } from '@/defaults/partner'

defineProps({
  partnerInfo: {
    type: Object as PropType<IPartner>,
    required: true,
    default: { ...PARTNER_INFO_INIT_STATE },
  }
})
import { useRoute } from 'vue-router'
const route = useRoute()

import { useMasterCodeForm } from '../composables/form'
const { insertMasterCodeDT } = useMasterCodeForm()
import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const datatableSlot = computed(() => {
  return isEditingMasterCode.value ? 'left' : 'default'
})

const isEditingMasterCode = computed(() =>
  route.name === 'partnerEdit' && route.query.editsection == 'mastercode' ? true : false
)

const newMasterCode = ref<IMasterCode[]>([])

const newMasterCodesDT = computed(() => insertMasterCodeDT(newMasterCode.value))

</script>
