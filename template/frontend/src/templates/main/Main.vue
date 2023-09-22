<template>
  <div
    class="app-container app-theme-white body-tabs-shadow fixed-header fixed-sidebar tw-overflow-x-hidden"
  >
    <div class="app-header header-shadow tw-bg-pri-900 header-text-light">
      <div class="app-header__logo px-0 px-md-4 tw-overflow-hidden">
        <a href="https://www.modgut.com" target="_blank">
          <div class="logo-src"></div>
        </a>
        <PartnerLogo src="\images\labMove_logo.png" class="tw-block lg:tw-hidden tw-ml-5" /> 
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
        <div class="tw-flex">
          <button type="button" class="hamburger hamburger--elastic mobile-toggle-nav tw-mr-5">
            <span class="hamburger-box">
              <span class="hamburger-inner"></span>
            </span>
          </button>
          <!-- <PartnerLogo src="\images\labMove_logo.png" />   -->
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
      <!-- <PartnerLogo src="\images\logo.webp" />
      <PartnerLogo src="\images\bria_logo.png" />
      <PartnerLogo src="\images\n-health_logo.png" />
      <PartnerLogo src="\images\valor_logo.png" />  -->
      <PartnerLogo src="\images\labMove_logo.png" />   
        <div class="app-header-right">
          <LocaleSwitch :dark="true" />
          <div class="header-btn-lg pl-3 ml-3">
            <div class="widget-content p-0">
              <div class="widget-content-wrapper">
                <div class="widget-content-left pr-2 d-none d-lg-inline">
                  <div class="widget-heading">
                    <!-- TODO Getting user fullname -->
                    Leroy Bates
                  </div>
                  <!-- TODO Getting user display role -->
                  <div class="widget-subheading">Super Admin</div>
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
                <template
                  v-for="(menu, mindex) in (category.menus as IMainNavigation[])"
                  :key="`c${cindex}-g${mindex}`"
                >
                  <li v-if="menu.submenus" :data-nav-group="menu.id" class="mm-active">
                    <a href="#" class="tw-flex tw-items-center tw-pl-0">
                      <div class="tw-w-11 tw-flex tw-items-center tw-justify-center">
                        <i :class="menu.icon" class="tw-text-lg"></i>
                      </div>
                      <span class="tw-font-bold">{{ t(menu.title) }}</span>
                      <i class="metismenu-state-icon pe-7s-angle-down caret-left"></i>
                    </a>
                    <ul>
                      <li
                        v-for="(sub, sindex) in menu.submenus"
                        :key="`c${cindex}-g${mindex}-m${sindex}`"
                        class="mb-n2"
                      >
                        <router-link tag="a" :to="{ name: sub.routeName }" class="px-3 h-auto mb-3">
                          <i class="metismenu-icon"></i>
                          {{ t(sub.title) }}
                        </router-link>
                      </li>
                    </ul>
                  </li>
                  <li
                    v-else
                    :class="{ 'mm-active': menu.routeName === route.name }"
                    class="tw-py-1"
                  >
                    <a
                      @click="$router.push({ name: menu.routeName })"
                      class="tw-flex tw-items-center tw-pl-0"
                    >
                      <div class="tw-w-8 tw-flex tw-items-center tw-justify-center tw-pl-6">
                        <i :class="menu.icon" class="metismenu-icon tw-text-lg"></i>
                      </div>
                      <span class="tw-pl-6">{{ t(menu.title) }}</span>
                    </a>
                  </li>
                </template>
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

import './js/demo'
import './js/scrollbar'
import UserDropdown from './components/UserDropdown.vue'
import LocaleSwitch from '@/components/built-in/LocaleSwitch.vue'
import PartnerLogo from '@/components/built-in/PartnerLogo.vue'

// Apply behavior of sidebar menus
// @ts-ignore
import app from './js/app'
// @ts-ignore
import sidebar from './js/sidebar'
// @ts-ignore
import { registerPersistMetisMenu } from './modules/persistMenu'
import { IMainNavigation } from '@/types'
import sidebarMenus from './configs/sidebarMenus.json'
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
