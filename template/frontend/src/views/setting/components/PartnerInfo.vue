<template>
  <Container :title="t('webSetting.logoAndInfo')" type="2Columns" bordered>
    <template #left>
      <PartnerNameCard
        :name="t('template', { th: partnerInfo.name_th, en: partnerInfo.name_en })"
        :logo="logoFile"
        disabled
      />
    </template>
    <template #right>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3 sm:tw-mt-auto tw-mt-10">
        <div v-for="(input, id) in partnerInfoFormConfig" :class="input.span">
          <InputBox
            :modelValue="partnerInfo[input.dataKey as keyof IPartner]"
            :id="(id as string)"
            :label="t(input.label)"
            :type="input.type"
            :required="input.required"
            :options="input.options"
            :showFilter="input.showFilter"
            :suffixAddon="input.suffixAddon"
            :helpText="input.helpText && t(input.helpText)"
            :isI18n="input.isI18n"
            readOnly
            disabled
            class="tw-mb-3"
          />
        </div>
      </div>
    </template>
  </Container>
</template>
<script lang="ts" setup>
import { PropType } from 'vue'

import Container from '@/components/Container.vue'
import InputBox from '@/components/InputBox.vue'
import PartnerNameCard from './PartnerNameCard.vue'

import { IPartner } from '@/types/data'
import { PARTNER_INFO_INIT_STATE } from '@/defaults/partner'
import { partnerInfoFormConfig } from '../configs/webConfig'

defineProps({
  partnerInfo: {
    type: Object as PropType<IPartner>,
    required: true,
    default: { ...PARTNER_INFO_INIT_STATE },
  },
  logoFile: { type: File as PropType<File | undefined> },
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()
</script>
