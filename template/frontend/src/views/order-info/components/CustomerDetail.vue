<template>
  <div>
    <Container :title="t('title.customerInfo')" bordered>
      <template #headerRight>
        <Button
          :label="t('title.kits')"
          icon="fa-solid fa-vial"
          buttonType="rightSlash"
          rounded
          class="c-btn-pri"
        />
      </template>
      <div class="tw-grid tw-grid-cols-12 tw-gap-3">
        <template v-for="(field, key) in form">
          <div v-if="key === 'nationality'" :class="field.span" class="tw-my-3">
            <label>{{ t(field.label) }}</label>
            <div class="tw-flex tw-items-center tw-gap-6">
              <div>
                <RadioButton inputId="nation-thai" name="nation" value="thai" disabled />
                <label for="nation-thai" class="tw-mb-0 tw-ml-2">{{ t('common.thai') }}</label>
              </div>
              <div>
                <RadioButton inputId="nation-other" name="nation" value="other" disabled />
                <label for="nation-other" class="tw-mb-0 tw-ml-2">{{ t('common.other') }}</label>
              </div>
            </div>
          </div>
          <InputBox v-else :id="key" :label="t(field.label)" disabled :class="field.span" />
        </template>
      </div>
    </Container>
  </div>
</template>
<script lang="ts" setup>
import { ref } from 'vue'
import RadioButton from 'primevue/radiobutton'
import Container from '@/components/Container.vue'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Form Config
import { config } from '../configs/customerConfig'
const form = ref(config)
</script>
