<template>
    <CustomerDetail :isConfirm="true" :editable="true"/>
    <HealthDetail data="0" editable="true"/>
</template>

<script setup lang="ts">
    import CustomerDetail from '../customer-info/components/CustomerDetail.vue'
    import HealthDetail from '../customer-info/components/HealthDetail.vue'
</script>