<template>
  <div>
    <div class="tw-text-xl">Current user account data</div>
    <div v-for="(data, key) in accountAuthStore">{{ key }}: {{ data }}</div>
  </div>
</template>
<script lang="ts" setup>
import { accountAuthStore } from '@/stores/auth'
</script>
