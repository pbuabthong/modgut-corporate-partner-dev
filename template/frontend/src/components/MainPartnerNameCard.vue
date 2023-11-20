<template>
    <div class="tw-relative tw-justify-center tw-bottom-20 tw-h-3/6">
    <span class="tw-w-20 tw-h-20 tw-rounded-full lg:tw-bg-white tw-absolute tw-mr-auto tw-ml-auto tw-left-0 tw-right-0 tw-z-10 tw-top-0"></span>
    <Card class="tw-bg-pri-900 tw-rounded-2xl tw-w-full tw-absolute tw-bottom-10">
        <template #content>
            <InputBox
            id = "partnerName"
            :modelValue="partnerName"
            type="text"
            :label="t('title.partnerName')"
            class="tw-text-white"/>
        </template>
    </Card>
    </div>
</template>

<script setup lang="ts">
import Card from 'primevue/card';
import InputBox from '@/components/InputBox.vue'
import { ref } from 'vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const partnerName = ref("")
</script>