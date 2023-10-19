<template>
    <DataTable :value="data">
        <Column header="Permission"></Column>
        <Column header="Super Admin"></Column>
        <Column header="Admin"></Column>
    </DataTable>
</template>

<script setup lang="ts" >
import DataTable from 'primevue/datatable';
import Column from 'primevue/column';
import { PropType } from 'vue';

defineProps({
    data: { type: Object as PropType<> , default: {} }
})
</script>