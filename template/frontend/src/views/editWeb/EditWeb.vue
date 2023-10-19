<template>
    <Container notitle>
        <Tab :data="tabConfig">
            <RoleTable :data="tableData"/>
        </Tab>
    </Container>
</template>

<script setup lang="ts">
    import Container from '@/Components/Container.vue'
    import Tab from '@/components/Tab.vue'
    
    import RoleTable from './components/RoleTable.vue'
    
    import {tabConfig} from './configs/editConfig' 

    import {tableData} from './configs/tableConfig'

</script>
