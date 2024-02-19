<template>
  <div>
    <Accordion :activeIndex="0">
      <AccordionTab
        :header="t('title.namingRequirements')"
        :pt="{
          toggleableContent: {
            class: 'tw-text-sm',
          },
        }"
      >
        <div class="tw-grid theme-lg:tw-grid-cols-3 tw-gap-12">
          <div>
            <div class="tw-font-bold tw-mb-3">1. {{ t(titleKey[type].nameEN) }}</div>
            <div class="tw-flex tw-flex-col tw-gap-3 tw-mb-3">
              {{ t('instruction.naming.nameEN.desc[0]') }}
            </div>
            <ul
              class="tw-list-disc tw-list-outside tw-font-medium tw-flex tw-flex-col tw-gap-3 tw-pl-4"
            >
              <li>
                {{ t('instruction.naming.nameEN.list[0]') }}
                <div class="tw-text-xs tw-text-slate-500">
                  {{ t('instruction.naming.nameEN.list[1]') }}
                </div>
              </li>
              <li>
                {{ t('instruction.naming.nameEN.list[2]', { typeTitle: t(titleKey[type].title) }) }}
                <div class="tw-text-xs tw-text-slate-500">
                  {{ t('instruction.naming.nameEN.list[3]') }}
                </div>
              </li>
            </ul>
          </div>
          <div>
            <div class="tw-font-bold tw-mb-3">2. {{ t(titleKey[type].nameTH) }}</div>
            <div class="tw-flex tw-flex-col tw-gap-3 tw-mb-3">
              <span>{{ t('instruction.naming.nameTH.desc[0]') }}</span>
              <span>{{ t('instruction.naming.nameTH.desc[1]') }}</span>
            </div>
            <ul
              class="tw-list-disc tw-list-outside tw-font-medium tw-flex tw-flex-col tw-gap-3 tw-pl-4"
            >
              <li>
                {{ t('instruction.naming.nameTH.list[0]', { typeTitle: t(titleKey[type].title) }) }}
                <div class="tw-text-xs tw-text-slate-500">
                  {{ t('instruction.naming.nameTH.list[1]') }}
                </div>
              </li>
            </ul>
          </div>
          <div>
            <div class="tw-font-bold tw-mb-3">3. {{ t('title.affiliateLocation') }}</div>
            <div class="tw-flex tw-flex-col tw-gap-3 tw-mb-3">
              <span>{{ t('instruction.naming.location.desc[0]') }}</span>
              <span>{{ t('instruction.naming.location.desc[1]') }}</span>
            </div>
            <ul class="tw-list-disc tw-list-inside tw-font-medium tw-flex tw-flex-col tw-gap-3">
              <li>{{ t('instruction.naming.location.list[0]') }}</li>
            </ul>
          </div>
        </div>
      </AccordionTab>
    </Accordion>
  </div>
</template>
<script lang="ts" setup>
import { PropType } from 'vue'

import Accordion from 'primevue/accordion'
import AccordionTab from 'primevue/accordiontab'

defineProps({
  type: { type: String as PropType<'partner' | 'affiliate'>, default: 'partner' },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

const titleKey = {
  partner: {
    nameEN: 'title.partnerNameEN',
    nameTH: 'title.partnerNameTHOptional',
    title: 'title.partner',
  },
  affiliate: {
    nameEN: 'title.affiliateNameEN',
    nameTH: 'title.affiliateNameTHOptional',
    title: 'title.affiliate',
  },
}
</script>
