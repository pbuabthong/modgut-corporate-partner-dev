<template>
  <div
    class="app-container app-theme-white body-tabs-shadow fixed-header fixed-sidebar tw-overflow-x-hidden"
  >
    <div class="app-header header-shadow tw-bg-pri-900 header-text-light">
      <div class="app-header__logo px-0 px-md-4 tw-overflow-hidden">
        <a href="https://www.modgut.com" target="_blank">
          <div class="logo-src"></div>
        </a>
        <PartnerLogo class="tw-hidden sm:tw-block theme-lg:tw-hidden tw-ml-6" />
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
        <PartnerLogo />
        <div class="app-header-right">
          <LocaleSwitch :dark="true" />
          <div class="header-btn-lg pl-3 ml-3">
            <div class="widget-content p-0">
              <div class="widget-content-wrapper">
                <div class="widget-content-left d-none d-lg-inline tw-pr-5">
                  <div class="widget-heading">
                    {{ getFullname(accountAuthStore) }}
                  </div>
                  <div
                    class="widget-subheading tw-flex tw-items-center tw-gap-2 tw-mb-1"
                    @mouseover="toggle"
                    @mouseleave="toggle"
                    aria-haspopup="true"
                    aria-controls="overlay_menu"
                  >
                    {{ getDisplayRoles(accountAuthStore)[0] }}
                    <Badge :value="numberOfPartnerRole + numberOfAffiliateRole" class="tw-bg-slate-500"></Badge>
                  </div>
                </div>
                <div class="card flex justify-content-center">
                  <Menu
                    ref="menu"
                    id="overlay_menu"
                    :model="items"
                    :popup="true"
                    class="tw-w-1/6 tw-py-5"
                  >
                    <template #start>
                      <div
                        class="tw-font-bold tw-flex tw-justify-center tw-items-center tw-gap-2 tw-text-lg tw-text-pri-900"
                      >
                        <i class="fa-solid fa-circle-user"></i>
                        {{ t('title.role') }}
                      </div>
                    </template>
                    <template #submenuheader="{ item }">
                      <span v-if="mockDisplayRoles.affiliate">{{ item.label }}</span>
                    </template>
                    <template #item="{ item }">
                      <span v-for="roles in mockDisplayRoles">
                        <span v-for="(role, key) in roles">
                          <span
                            v-if="key === item.label"
                            class="tw-px-6 tw-mb-2 tw-flex tw-flex-col"
                          >
                            <div>{{ item.label }}</div>
                            <div class="tw-font-bold tw-text-pri-800">{{ role }}</div>
                          </span>
                        </span>
                      </span>
                    </template>
                  </Menu>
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
                  <li
                    v-if="menu.submenus"
                    :data-nav-group="menu.id"
                    class="mm-active tw-cursor-pointer"
                  >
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
                    v-else-if="checkPermissions(menu.routeName)"
                    :class="{ 'mm-active': menu.routeName === route.name }"
                    class="tw-py-1"
                  >
                    <a
                      @click="$router.push({ name: menu.routeName })"
                      class="tw-flex tw-items-center tw-pl-0 tw-cursor-pointer"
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
import { watch, onMounted, ref } from 'vue'
import { accountAuthStore } from '@/stores/auth'
import { getFullname, getDisplayRoles } from '@/utils/profile'

import './js/demo'
import './js/scrollbar'
import UserDropdown from './components/UserDropdown.vue'
import LocaleSwitch from '@/components/built-in/LocaleSwitch.vue'
import PartnerLogo from '@/components/built-in/PartnerLogo.vue'
import Badge from 'primevue/badge'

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

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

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

function checkPermissions(routeName: string) {
  const destination = router.getRoutes().find((route) => route.name === routeName)
  const permissionList = destination?.meta?.permissions as string[]
  if (!permissionList) return true
  if (permissionList.length)
    return accountAuthStore.permissions.some((perm: string) => permissionList.includes(perm))
  return true
}

// Display Role Menu
import Menu from 'primevue/menu'

let mockDisplayRoles = ref({
  mainPartner: { 'Super Admin': 'BML Manage', 'Admin': 'N-Health Staff' },
  affiliate: { 'Site Admin': 'Hospital Staff' },
})

let numberOfPartnerRole = ref(Object.keys(mockDisplayRoles.value.mainPartner).length)
let numberOfAffiliateRole = ref(Object.keys(mockDisplayRoles.value.affiliate).length)

const menu = ref()
const items = ref([
  {
    label: t('title.partner'),
    class: numberOfPartnerRole.value === 0 ? 'tw-hidden' : 'tw-show;',
    items: [
      {
        label: 'Super Admin',
      },
      {
        label: 'Admin',
      },
    ],
  },
  {
    label: t('title.affiliate'),
    class: numberOfAffiliateRole.value === 0 ? 'tw-hidden' : 'tw-show;',
    items: [
      {
        label: 'Site Admin',
      },
      {
        label: 'Doctor',
      },
      {
        label: 'Nurse',
      },
    ],
  },
])

const toggle = (event: any) => {
  menu.value.toggle(event)
}
</script>
