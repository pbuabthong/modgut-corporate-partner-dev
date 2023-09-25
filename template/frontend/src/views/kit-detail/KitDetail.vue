<template>
    <Container notitle>
        <Tab :data="tab_data"/>
    </Container>
</template>

<script setup lang="ts">
    import { PropType, ref} from 'vue'
    import Container from '@/components/Container.vue'
    import Tab from '@/components/Tab.vue'

    import {config} from './configs/kitConfig' 
    const tab_data = ref(config).value
</script>