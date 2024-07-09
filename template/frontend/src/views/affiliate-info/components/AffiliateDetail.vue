<template>
  <div>
    <Container :title="t('title.affiliateInfo')" icon="fa-solid fa-building" bordered>
      <template #headerRight>
        <div class="tw-flex sm:tw-flex-row tw-flex-col tw-gap-3 tw-items-end sm:tw-items-center">
          <SwitchToggler
            v-model="affiliate.is_active"
            :offLabel="AFFILIATE_STATUSES[0]"
            :onLabel="AFFILIATE_STATUSES[1]"
            disabled
            class="sm:tw-order-first tw-order-last"
          />
          <CButton
            v-if="rightToEditAffiliate"
            @click="router.push({ name: 'editAffiliate', params: { id: affiliate.id } })"
            :label="t('action.editAffiliate')"
            icon="fa-solid fa-pen-to-square"
            buttonType="rightSlash"
            rounded
            class="c-btn-pri"
          />
        </div>
      </template>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <div v-for="(field, key) in formConfig" :class="field.span">
          <InputBox
            :id="key as string"
            :modelValue="affiliate[field.dataKey as keyof IAffiliate]"
            :label="t(field.label)"
            :badge="field.badge"
            :type="field.type"
            :options="field.options"
            :isI18n="field.isI18n"
            :required="field.required"
            :helpText="field.helpText && t(field.helpText)"
            :caseConverter="field.caseConverter"
            readOnly
            disabled
            class="tw-w-full"
          />
        </div>
      </div>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { PropType, computed } from 'vue'

defineProps({
  affiliate: { type: Object as PropType<IAffiliate>, required: true },
  formConfig: { type: Object as PropType<IAffiliateForm>, required: true },
})

import CButton from '@/components/Button.vue'
import SwitchToggler from '@/components/SwitchToggler.vue'
import Container from '@/components/Container.vue'
import InputBox from '@/components/InputBox.vue'

import { IAffiliate } from '@/types/data'
import { AFFILIATE_STATUSES } from '@/defaults'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

// Right to edit -------------------------------------------------------

import { checkRightToAccess } from '@/utils/auth'
import { IAffiliateForm } from '@/types/form'
const rightToEditAffiliate = computed(() => checkRightToAccess(['edit_affiliate']))

// ---------------------------------------------------------------------
</script>
