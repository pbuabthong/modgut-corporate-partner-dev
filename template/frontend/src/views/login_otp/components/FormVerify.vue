<template>
  <div>
    <BoxContainer>
      <div
        class="tw-flex xl:tw-flex-row tw-flex-col tw-justify-between xl:tw-items-center xl:tw-mb-6 tw-mb-1"
      >
        <BothLogo
          isLoginPage
          class="xl:tw-mb-0 tw-mb-3 tw-flex tw-items-center tw-justify-center xl:tw-order-first tw-order-last"
        />
        <LocaleSwitch class="tw-flex tw-flex-row-reverse xl:tw-mt-5 tw-mb-3 tw-mt-1" />
      </div>

      <div class="tw-flex tw-flex-col tw-justify-center tw-items-center tw-gap-5 tw-pt-5">
        <div class="tw-text-8xl tw-text-teal-900">
          <i class="fa-solid fa-comment-dots"></i>
        </div>
        <span class="tw-text-xl tw-font-bold tw-text-teal-900">{{ t('common.verification') }}</span>
        <div class="tw-w-full">
          <span class="tw-flex tw-flex-col tw-justify-center tw-items-center tw-text-center">
            {{ t('instruction.youWillReceiveOtp') }}
          </span>
          <InputGroup class="tw-mb-3 tw-mt-5 tw-text-sm tw-font-normal">
            <InputText :placeholder="t('common.otp')" v-model="identifier" id="identifier" />
            <ButtonVue
              class="tw-text-sm tw-gap-2 tw-w-5/12 tw-justify-center tw-items-center"
              :class="{
                'tw-bg-stone-500': cooldown_counting,
                'tw-bg-teal-600': !cooldown_counting,
              }"
              @click="emit('sendOtp')"
              :disabled="cooldown_counting"
            >
              <span>{{ t('action.resendOtp') }}</span>
              <span v-if="cooldown_counting">[{{ cooldown_time }}]</span>
            </ButtonVue>
          </InputGroup>
          <span class="tw-text-xs tw-text-slate-700">Ref code: {{}}</span>
        </div>
      </div>
      <hr class="tw-my-6" />
      <div class="tw-flex">
        <a
          class="text-left tw-flex tw-items-center tw-gap-2 tw-font-medium tw-text-teal-900 tw-w-2/4"
          href="/login"
        >
          <i class="fa-solid fa-arrow-left"></i>
          {{ t('action.backToLogin') }}
        </a>
        <div class="text-right tw-flex-auto tw-w-2/4">
          <Button
            :label="t('common.confirm')"
            icon="fa-solid fa-caret-right"
            size="large"
            class="c-btn-pri"
          />
        </div>
      </div>
    </BoxContainer>
  </div>
</template>
<script lang="ts" setup>
import BoxContainer from '@/components/BoxContainer.vue'
import Button from '@/components/Button.vue'
import BothLogo from '@/components/built-in/BothLogo.vue'
import LocaleSwitch from '@/components/built-in/LocaleSwitch.vue'
import InputGroup from 'primevue/inputgroup'
import ButtonVue from 'primevue/button'
import InputText from 'primevue/inputtext'

import { useI18n } from 'vue-i18n'
import { ref, watch } from 'vue'
const { t } = useI18n()

const cooldown_time = ref(30)
const identifier = ref('')
const cooldown_counting = ref(false)
const emit = defineEmits(['sendOtp'])

const props = defineProps({
  counting: { type: Boolean, default: false },
})

watch(
  () => props.counting,
  () => {
    counting_cooldown()
  }
)

const counting_cooldown = () => {
  cooldown_counting.value = true;

  let cooldownInterval = setInterval(() => {
    cooldown_time.value--;

    if (cooldown_time.value === 0) {
      clearInterval(cooldownInterval);
      cooldown_time.value = 30;
      cooldown_counting.value = false;
    }
  }, 1000);
};
</script>
