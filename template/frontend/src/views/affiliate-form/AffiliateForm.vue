<template>
  <div>
    <Container :title="pageTitle" icon="fa-solid fa-building" type="2Columns">
      <template #left>
        <template v-if="route.name === 'addAffiliate'">
          <InlineDisplay :title="t('title.affiliateAmount')" size="lg" class="tw-mb-6">
            {{ amount }}
          </InlineDisplay>
          <DataTable
            :data="affiliates"
            :headers="headers.addTable"
            size="sm"
            :paginator="false"
          ></DataTable>
        </template>
        <template v-else-if="route.name === 'editAffiliate'">
          <TitleBox :title="t('title.dataBeforeChange')" class="tw-mb-6" />
          <InlineDisplay
            v-for="(data, key) in dataBeforeChange"
            :title="t(headers.editDisplay[key].titleKey)"
            class="tw-my-6"
          >
            {{ data }}
          </InlineDisplay>
        </template>
      </template>
      <template #right>
        <div class="tw-w-2/3 tw-mx-auto">
          <InputBox
            v-model="data.name"
            id="name"
            :label="t('title.affiliateName')"
            placeholder="test"
            class="tw-w-full tw-mb-6"
          />
          <InputBox
            v-model="data.type"
            id="type"
            type="dropdown"
            :options="AFFILIATE_OPTIONS"
            :label="t('title.type')"
            placeholder="test"
            class="tw-w-full tw-mb-6"
          />
          <InputBox
            v-model="data.email"
            id="email"
            :label="t('title.email')"
            placeholder="test"
            class="tw-w-full"
          />
        </div>
      </template>
      <template #bottom>
        <div class="tw-flex tw-items-center tw-justify-end tw-gap-3 tw-mt-12">
          <Button
            @click="router.push({ name: 'affiliates' })"
            :label="t('common.cancel')"
            icon="fa-solid fa-xmark"
            buttonType="rightSlash"
            rounded
            class="c-btn-slate"
          />
          <Button
            :label="t('common.save')"
            icon="fa-solid fa-floppy-disk"
            buttonType="rightSlash"
            rounded
            class="c-btn-pri"
          />
        </div>
      </template>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { computed, ref } from 'vue'
import Container from '@/components/Container.vue'
import InlineDisplay from '@/components/InlineDisplay.vue'
import DataTable from '@/components/DataTable.vue'
import TitleBox from '@/components/TitleBox.vue'

import type { IAffiliate } from '@/types/data'
import { AFFILIATE_OPTIONS } from '@/assets/default'

interface IAffiliateTableRow {
  name: string
  type: string
}

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

const amount = ref(0)
const affiliates = ref<IAffiliateTableRow[]>([])
import headers from './json/headers.json'

const pageTitle = computed(() => {
  if (route.name === 'addAffiliate') return t('action.addAffiliate')
  if (route.name === 'editAffiliate') return t('action.editAffiliate')
})

const data = ref<IAffiliate>({ id: '', name: '', type: '', email: '' })
const dataBeforeChange = JSON.parse(JSON.stringify(data.value)) as IAffiliate
if (route.name === 'editAffiliate') {
  // TODO: Remove and get from API
  data.value = {
    id: 'abc',
    name: 'Foo Bar',
    type: 'Hospital',
    email: 'a@b.com',
  }
}
</script>
