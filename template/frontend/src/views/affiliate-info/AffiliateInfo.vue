<template>
  <div>
    <AffiliateDetail :affiliate="affiliate" :formConfig="config" />
    <AffiliateAccounts
      :affiliate="affiliate"
      :siteAdmin="siteAdmin"
      :accounts="accountTable"
      :maximumAccounts="maximumAccounts"
      :availableAccounts="availableAccounts"
    />
  </div>
</template>
<script lang="ts" setup>
import { onBeforeMount } from 'vue'

import AffiliateDetail from './components/AffiliateDetail.vue'
import AffiliateAccounts from './components/AffiliateAccounts.vue'

import { useRoute } from 'vue-router'
const route = useRoute()

// Affiliate Info ------------------------------------------------------

import { useAffiliateInfo } from './composables/affiliateInfo'
const {
  config,
  affiliate,
  siteAdmin,
  accountTable,
  maximumAccounts,
  availableAccounts,
  loadAffiliateInfo,
} = useAffiliateInfo()

onBeforeMount(async () => {
  if (!route.params.id) return
  await loadAffiliateInfo(route.params.id as string)
})

// ---------------------------------------------------------------------
</script>
