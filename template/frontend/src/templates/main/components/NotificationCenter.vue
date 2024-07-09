<template>
  <div id="notification-center" class="dropdown tw-ml-3">
    <button
      ref="notificationButton"
      type="button"
      aria-haspopup="true"
      aria-expanded="false"
      data-toggle="dropdown"
      class="position-relative p-0 btn"
    >
      <span class="icon-wrapper icon-wrapper-alt rounded-circle" style="width: 42px; height: 42px">
        <span class="icon-wrapper-bg"></span>
        <i class="icon ion-android-notifications"></i>
        <span class="badge badge-dot badge-dot-sm">Notifications</span>
      </span>
      <span
        v-if="unreadNotification.count"
        id="unread-red-dot"
        class="position-absolute bg-danger rounded-circle"
        style="width: 1em; height: 1em; top: 0; right: 0"
      ></span>
    </button>
    <div
      id="notification-center-container"
      tabindex="-1"
      role="menu"
      aria-hidden="true"
      class="dropdown-menu-xl rm-pointers dropdown-menu dropdown-menu-right tw-mt-3 tw-py-0 tw-rounded-3xl tw-border-0"
    >
      <div class="tw-text-center tw-py-6 tw-bg-pri-900 tw-text-white tw-rounded-t-3xl">
        <div class="tw-text-lg tw-font-medium tw-mb-1">{{ t('title.notifications') }}</div>
        <div class="tw-font-medium">
          {{ t('instruction.newNotifications', { count: unreadNotification.count }) }}
        </div>
      </div>
      <div class="tw-bg-white tw-rounded-b-3xl tw-max-h-96 tw-overflow-y-scroll">
        <div>
          <div class="tw-text-base tw-font-bold tw-bg-slate-100 tw-p-3 tw-border-b">
            {{ t('title.unreadNotifications') }}
          </div>
          <div
            v-if="!unreadNotification.count"
            class="tw-text-center tw-text-slate-500 tw-py-6 tw-border-b"
          >
            {{ t('instruction.emptyUnreadNotification') }}
          </div>
          <div
            v-for="(unreadItem, index) in unreadNotification.list"
            :class="{ 'tw-border-t': index }"
            class="tw-p-3"
          >
            <div class="tw-mb-1 tw-flex tw-gap-3">
              <div class="tw-font-medium tw-flex-1">{{ t('template', unreadItem.data) }}</div>
              <i class="fa-solid fa-circle-dot fa-xs tw-text-rose-500"></i>
            </div>
            <div class="tw-text-pri-800 tw-font-medium tw-text-sm">
              {{ getRelativeTime(unreadItem.timestamp) }}
            </div>
          </div>
        </div>
        <div v-if="readNotification.count">
          <div class="tw-text-base tw-font-bold tw-bg-slate-100 tw-p-3 tw-border-b">
            {{ t('title.readNotifications') }}
          </div>
          <div
            v-for="(readItem, index) in readNotification.list"
            :class="{ ' tw-border-t': index }"
            class="tw-p-3"
          >
            <div class="tw-mb-1">
              <div class="tw-font-medium">{{ t('template', readItem.data) }}</div>
            </div>
            <div class="tw-text-pri-800 tw-font-medium tw-text-sm">
              {{ getRelativeTime(readItem.timestamp) }}
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { onMounted, ref, watch } from 'vue'
import { getRelativeTime } from '@/utils/date'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Get Notification ------------------------------------------

import { useNotification } from '@/composables/notification'
const { readNotification, unreadNotification, readAllNotification } = useNotification()

// -----------------------------------------------------------

// Notification State Handler --------------------------------

const notificationButton = ref<HTMLButtonElement>()

const isOpening = ref(false)

onMounted(() => {
  const element = notificationButton.value
  if (!element) return
  // Create a new observer to watch the notification center open/close state.
  const observer = new MutationObserver((mutations) => {
    mutations.forEach((mutation) => {
      // If the mutation is not an attribute change, ignore it.
      if (mutation.type !== 'attributes') return
      // If the mutation is not the attribute we want, ignore it.
      const attributeName = mutation.attributeName
      if (!attributeName || attributeName !== 'aria-expanded') return
      // Update the state.
      isOpening.value = element.getAttribute(attributeName) === 'true'
    })
  })
  observer.observe(element, { attributes: true })
})

// Read all notification when notification center is closed.
watch(
  () => isOpening.value,
  (to, from) => {
    if (from === true && to === false) readAllNotification()
  }
)

// -----------------------------------------------------------
</script>
