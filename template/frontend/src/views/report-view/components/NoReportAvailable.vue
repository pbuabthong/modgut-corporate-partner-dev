<template>
    <div>
      <Container notitle>
        <div class="tw-flex tw-items-center tw-justify-center tw-text-4xl tw-h-screen tw-font-medium">
            {{ t('empty.report') }}
        </div>
      </Container>
    </div>
</template>
<script lang="ts" setup>
import { useI18n } from 'vue-i18n'
const { t } = useI18n()
import Container from '@/components/Container.vue'
</script>