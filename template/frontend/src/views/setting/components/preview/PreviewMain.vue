<template>
  <div
    class="app-container app-theme-white body-tabs-shadow fixed-header fixed-sidebar tw-absolute"
    style="transform: scale(80%)"
  >
    <div class="app-header header-shadow header-text-light" style="background-color: #004c48">
      <div class="app-header__logo px-0 px-md-4 tw-overflow-hidden">
        <div class="logo-src"></div>
        <div class="header__pane tw-ml-auto">
          <div>
            <span class="hamburger-box">
              <span class="hamburger-inner"></span>
            </span>
          </div>
        </div>
      </div>
      <div class="app-header__content rounded tw-justify-between">
        <div class="tw-flex">
          <PartnerLogo :src="props.src" />
        </div>
        <Skeleton width="20rem" class="tw-rounded-lg tw-h-10" style="background-color: #004c48" />
      </div>
    </div>
    <div class="app-main d-flex tw-h-fit" style="width: 100vw">
      <div class="app-sidebar sidebar-shadow sidebar-text-light" style="background-color: #004c48">
        <div class="scrollbar-sidebar overflow-auto tw-flex tw-flex-col">
          <div class="app-sidebar__inner">
            <ul class="vertical-nav-menu metismenu">
              <div v-for="n in 7" :key="n">
                <Skeleton
                  height="2rem"
                  class="my-4 tw-rounded-lg"
                  style="background-color: #004c48"
                />
              </div>
            </ul>
          </div>
        </div>
      </div>
      <div class="position-relative app-main__outer tw-w-full">
        <div class="border-round border-1 surface-border p-4 surface-card tw-w-full">
          <div class="tw-flex">
            <Skeleton height="2rem" class="tw-rounded-lg tw-mr-4" />
            <Skeleton height="2rem" class="tw-rounded-lg tw-ml-4" />
          </div>
          <Skeleton height="10rem" class="tw-rounded-lg tw-my-6" />
          <div class="tw-flex tw-my-6">
            <Skeleton height="20rem" class="tw-rounded-lg tw-mr-4" />
            <Skeleton height="20rem" class="tw-rounded-lg tw-ml-4" />
          </div>
          <div class="tw-flex">
            <Skeleton height="2rem" class="tw-rounded-lg tw-mr-4" />
            <Skeleton height="2rem" class="tw-rounded-lg tw-ml-4" />
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import Skeleton from 'primevue/skeleton'
import PartnerLogo from './PartnerLogo.vue'

const props = defineProps({
  src: {
    type: String,
    required: true,
  },
})
</script>
