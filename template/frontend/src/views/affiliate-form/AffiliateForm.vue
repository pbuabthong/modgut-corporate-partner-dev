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
            v-for="(field, key) in form"
            v-model="data[field.dataKey]"
            :id="key"
            :label="t(field.label)"
            :type="field.type"
            :options="field.options"
            :required="field.required"
            class="tw-w-full tw-mb-6"
          />
          <div v-if="route.name === 'addAffiliate'" class="tw-mt-6 tw-pt-6 tw-border-t">
            <Button
              @click="addAffiliate"
              :label="t('common.add')"
              icon="fa-solid fa-plus"
              :disabled="isIncompleteForm"
              class="c-btn-pri tw-p-1 tw-w-full"
            />
          </div>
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
import { computed, reactive, ref } from 'vue'
import Container from '@/components/Container.vue'
import InlineDisplay from '@/components/InlineDisplay.vue'
import DataTable from '@/components/DataTable.vue'
import TitleBox from '@/components/TitleBox.vue'

import type { IAffiliate } from '@/types/data'
import { AFFILIATE_FORM_INITIATE_STATE } from '@/assets/default'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter, useRoute } from 'vue-router'
const router = useRouter()
const route = useRoute()

import headers from './configs/headers.json'
const affiliates = ref<IAffiliate[]>([])
const amount = computed(() => affiliates.value.length)

const pageTitle = computed(() => {
  if (route.name === 'addAffiliate') return t('action.addAffiliate')
  if (route.name === 'editAffiliate') return t('action.editAffiliate')
})

const data = reactive<IAffiliate>({ ...AFFILIATE_FORM_INITIATE_STATE })
const dataBeforeChange = ref<IAffiliate>()
const EXCEPT_FIELDS = ['id', 'location', 'email']
const isIncompleteForm = computed(() =>
  Object.entries(data).some(([key, val]) => {
    if (EXCEPT_FIELDS.includes(key)) return false
    return AFFILIATE_FORM_INITIATE_STATE[key as keyof IAffiliate] === val
  })
)

// Reset data of the form to initial state
function resetFormData() {
  Object.entries(AFFILIATE_FORM_INITIATE_STATE).forEach(([key, val]) => {
    data[key as keyof IAffiliate] = val as never
  })
}

// Add new affiliate to the table (unsave)
function addAffiliate() {
  const dataInstance = JSON.parse(JSON.stringify(data)) as IAffiliate
  affiliates.value.push(dataInstance)
  resetFormData()
}

if (route.name === 'addAffiliate') {
  // TODO: Getting list of affiliates from API
  affiliates.value = [
    { id: 1, name: 'Foo Bar', location: 'John Smith', type: 'Hospital', email: '' },
  ]
}

if (route.name === 'editAffiliate') {
  // TODO: Getting current affiliate data from API
  data.id = 999
  data.name = 'Foo Bar'
  data.location = 'John Smith'
  data.type = 'Hospital'
  data.email = 'a@b.com'
  dataBeforeChange.value = JSON.parse(JSON.stringify(data))
}

// Form config
import { IAffiliateForm } from '@/types/form'
import formConfig from './configs/formConfig'
const form = reactive<IAffiliateForm>(formConfig)
</script>
