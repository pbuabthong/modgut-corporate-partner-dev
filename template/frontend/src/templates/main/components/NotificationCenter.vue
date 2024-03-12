<template>
  <div id="notification-center" class="dropdown tw-ml-3">
    <button
      @click="readAllNotification"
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
        v-if="!openedNotification && notification.unread_count"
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
      class="dropdown-menu-xl rm-pointers dropdown-menu dropdown-menu-right tw-mt-3 tw-py-0 tw-rounded-2xl tw-border-0"
    >
      <div class="tw-text-center tw-py-6 tw-bg-pri-900 tw-text-white tw-rounded-t-3xl">
        <div class="tw-text-lg tw-font-medium tw-mb-1">{{ t('title.notifications') }}</div>
        <div class="tw-font-medium">
          {{ t('instruction.newNotifications', { count: notification.unread_count }) }}
        </div>
      </div>
      <div class="tw-bg-white tw-rounded-b-3xl tw-max-h-96 tw-overflow-y-scroll">
        <div v-if="!notification.unread_count" class="tw-text-center tw-text-slate-500 tw-py-6">
          {{ t('instruction.emptyUnreadNotification') }}
        </div>
        <div v-for="unreadItem in notification.unread_list" class="tw-p-3 tw-border-t">
          <div class="tw-mb-1">
            <div class="tw-font-medium">{{ t('template', unreadItem.data) }}</div>
          </div>
          <div class="tw-text-pri-800 tw-font-medium tw-text-sm">
            {{ getRelativeTime(unreadItem.timestamp) }}
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { getRelativeTime } from '@/utils/date'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

// Get Notification ------------------------------------------

import { useNotification } from '@/composables/notification'
const { notification, readAllNotification, openedNotification } = useNotification()

// -----------------------------------------------------------
</script>
