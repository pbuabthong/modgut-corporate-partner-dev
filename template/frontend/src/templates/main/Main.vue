<template>
  <div
    class="app-container app-theme-white body-tabs-shadow fixed-header fixed-sidebar tw-overflow-x-hidden"
  >
    <div class="app-header header-shadow tw-bg-pri-900 header-text-light">
      <div class="app-header__logo px-0 px-md-4 tw-overflow-hidden">
        <a href="https://www.modgut.com" target="_blank">
          <div class="logo-src"></div>
        </a>
        <div class="header__pane tw-ml-auto">
          <div>
            <button
              type="button"
              class="hamburger close-sidebar-btn hamburger--elastic"
              data-class="closed-sidebar"
            >
              <span class="hamburger-box">
                <span class="hamburger-inner"></span>
              </span>
            </button>
          </div>
        </div>
      </div>
      <div class="app-header__mobile-menu">
        <div>
          <button type="button" class="hamburger hamburger--elastic mobile-toggle-nav">
            <span class="hamburger-box">
              <span class="hamburger-inner"></span>
            </span>
          </button>
        </div>
      </div>
      <div class="app-header__menu">
        <span>
          <button
            type="button"
            class="btn-icon btn-icon-only btn btn-primary btn-sm mobile-toggle-header-nav"
          >
            <span class="btn-icon-wrapper">
              <i class="fa fa-ellipsis-v fa-w-6"></i>
            </span>
          </button>
        </span>
      </div>
      <div class="app-header__content rounded">
        <div class="app-header-right">
          <LocaleSwitch />
          <div class="header-btn-lg pl-3 ml-3">
            <div class="widget-content p-0">
              <div class="widget-content-wrapper">
                <div class="widget-content-left pr-2 d-none d-lg-inline">
                  <div class="widget-heading">
                    <!-- TODO: {{ $store.state.user_info?.first_name }} {{ $store.state.user_info?.last_name }} -->
                  </div>
                  <!-- TODO: <div class="widget-subheading">Researcher</div> -->
                </div>
                <user-dropdown />
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
    <div class="app-main d-flex h-100">
      <div class="app-sidebar sidebar-shadow tw-bg-pri-900 sidebar-text-light">
        <div class="app-header__logo">
          <div class="logo-src"></div>
          <div class="header__pane ml-auto">
            <div>
              <button
                type="button"
                class="hamburger close-sidebar-btn hamburger--elastic"
                data-class="closed-sidebar"
              >
                <span class="hamburger-box">
                  <span class="hamburger-inner"></span>
                </span>
              </button>
            </div>
          </div>
        </div>
        <div class="app-header__mobile-menu">
          <div>
            <button type="button" class="hamburger hamburger--elastic mobile-toggle-nav">
              <span class="hamburger-box">
                <span class="hamburger-inner"></span>
              </span>
            </button>
          </div>
        </div>
        <div class="app-header__menu">
          <span>
            <button
              type="button"
              class="btn-icon btn-icon-only btn btn-primary btn-sm mobile-toggle-header-nav"
            >
              <span class="btn-icon-wrapper">
                <i class="fa fa-ellipsis-v fa-w-6"></i>
              </span>
            </button>
          </span>
        </div>
        <div class="scrollbar-sidebar overflow-auto">
          <div class="app-sidebar__inner">
            <ul class="vertical-nav-menu metismenu">
              <div v-for="(category, cindex) in sidebarMenus" :key="`c${cindex}`">
                <li class="app-sidebar__heading">{{ t(category.title) }}</li>
                <li
                  v-for="(group, gindex) in category.groups"
                  :key="`c${cindex}-g${gindex}`"
                  :data-nav-group="group.id"
                  class="mm-active"
                >
                  <a href="#" class="tw-flex tw-items-center tw-pl-0">
                    <div class="tw-w-11 tw-flex tw-items-center tw-justify-center">
                      <i :class="group.icon" class="tw-text-lg"></i>
                    </div>
                    <span class="tw-font-bold">{{ t(group.title) }}</span>
                    <i class="metismenu-state-icon pe-7s-angle-down caret-left"></i>
                  </a>
                  <ul>
                    <li
                      v-for="(menu, mindex) in group.menus"
                      :key="`c${cindex}-g${gindex}-m${mindex}`"
                      class="mb-n2"
                    >
                      <router-link tag="a" :to="{ name: menu.routeName }" class="px-3 h-auto mb-3">
                        <i class="metismenu-icon"></i>
                        {{ t(menu.title) }}
                      </router-link>
                    </li>
                  </ul>
                </li>
              </div>
            </ul>
          </div>
        </div>
      </div>
      <div class="position-relative app-main__outer tw-w-full">
        <div class="app-main__inner">
          <RouterView />
        </div>
      </div>
    </div>
  </div>
</template>
<script setup lang="ts">
import { watch, onMounted } from 'vue'

import './assets/js/demo'
import './assets/js/scrollbar'
import UserDropdown from './components/UserDropdown.vue'
import LocaleSwitch from './components/LocaleSwitch.vue'

// Apply behavior of sidebar menus
// @ts-ignore
import app from './assets/js/app'
// @ts-ignore
import sidebar from './assets/js/sidebar'
// @ts-ignore
import { registerPersistMetisMenu } from './assets/modules/persistMenu'
import sidebarMenus from './assets/json/sidebarMenus.json'
onMounted(() => {
  app()
  sidebar()
  registerPersistMetisMenu('data-nav-group')
})

// Route Watcher
import { useRoute } from 'vue-router'
const route = useRoute()
watch(route, () => {
  let isActive
  // Close sidebar
  const navbarElement = document.querySelector('.mobile-toggle-nav') as HTMLButtonElement
  isActive = navbarElement.classList.contains('is-active')
  if (isActive) navbarElement.click()
  // Close dropdown in mobile
  const dropdownButtonElement = document.querySelector(
    '.mobile-toggle-header-nav'
  ) as HTMLButtonElement
  isActive = dropdownButtonElement.classList.contains('active')
  if (isActive) dropdownButtonElement.click()
  // Close drodpown in desktop
  const dropdownElement = document.querySelector('.rm-pointers') as HTMLElement
  isActive = dropdownElement.classList.contains('show')
  if (isActive) dropdownElement.classList.remove('show')
})

import { useI18n } from 'vue-i18n'
const { t } = useI18n()
</script>
