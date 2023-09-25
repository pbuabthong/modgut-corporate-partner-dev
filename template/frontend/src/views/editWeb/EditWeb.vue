<template>
    <Container notitle>
        <Tab :data="tab_data"/>
    </Container>
</template>

<script setup lang="ts">
    import {ref} from 'vue'
    import Container from '@/Components/Container.vue'
    import Tab from '@/components/Tab.vue'

    import {config} from './configs/editConfig' 
    const tab_data = ref(config).value
</script>