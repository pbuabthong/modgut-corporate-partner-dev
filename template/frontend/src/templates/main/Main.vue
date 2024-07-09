<template>
  <div
    class="app-container app-theme-white body-tabs-shadow fixed-header fixed-sidebar tw-overflow-x-hidden"
  >
    <div class="app-header header-shadow tw-bg-pri-900 header-text-light">
      <div class="app-header__logo px-0 px-md-4 tw-overflow-hidden">
        <a href="https://www.modgut.com" target="_blank">
          <div class="logo-src"></div>
        </a>
        <PartnerLogo class="tw-hidden sm:tw-block theme-lg:tw-hidden tw-ml-3" />
        <CurrentAffiliateTag class="tw-hidden sm:tw-block theme-lg:tw-hidden" />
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
      <div class="app-header__content rounded mobile-nav">
        <div class="mobile-nav-content">
          <PartnerLogo />
          <CurrentAffiliateTag />
        </div>
        <div class="app-header-right">
          <LocaleSwitch :dark="true" />
          <NotificationCenter />
          <div class="header-btn-lg pl-3 ml-3">
            <div class="widget-content p-0">
              <div class="widget-content-wrapper">
                <div class="widget-content-left d-none d-lg-inline tw-pr-5">
                  <div class="widget-heading">
                    {{ getFullname(accountAuthStore) }}
                  </div>
                  <div
                    class="widget-subheading tw-flex tw-items-center tw-gap-1 tw-mb-1"
                    aria-haspopup="true"
                    aria-controls="overlay_menu"
                  >
                    {{ getDisplayRoles(accountAuthStore)[0] }}
                    <template v-if="accountAuthStore.roles.length > 1">
                      <Badge
                        :value="`+${accountAuthStore.roles.length - 1}`"
                        @click="toggleRoleList"
                        class="tw-bg-slate-500 tw-cursor-pointer"
                      />
                    </template>
                  </div>
                </div>
                <div class="card flex justify-content-center">
                  <Menu
                    ref="roleList"
                    id="role-list"
                    :model="roleListItems"
                    :popup="true"
                    class="tw-mt-3 tw-px-1"
                    style="position: fixed; top: 50.5px"
                    :pt="{ 'submenu-header': 'tw-px-3 tw-py-0 tw-mt-3' }"
                  >
                    <template #start>
                      <div
                        class="tw-font-bold tw-flex tw-justify-center tw-items-center tw-gap-2 tw-text-pri-900 tw-my-3 tw-pb-3 tw-border-b"
                      >
                        <i class="fa-solid fa-circle-user"></i>
                        {{ t('title.role') }}
                      </div>
                    </template>
                    <template #submenuheader="{ item }">
                      <div>{{ item.label }}</div>
                    </template>
                    <template #item="{ item }">
                      <div class="tw-px-3 tw-py-1 tw-my-1">
                        <div>{{ item.system_role }}</div>
                        <div class="tw-font-bold tw-text-pri-800">{{ item.display_role }}</div>
                      </div>
                    </template>
                  </Menu>
                </div>
                <UserDropdown />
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
        <div class="scrollbar-sidebar overflow-auto tw-flex tw-flex-col">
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
                        <RouterLink tag="a" :to="{ name: sub.routeName }" class="px-3 h-auto mb-3">
                          <i class="metismenu-icon"></i>
                          {{ t(sub.title) }}
                        </RouterLink>
                      </li>
                    </ul>
                  </li>
                  <li
                    v-else-if="checkPermissions(menu.routeName)"
                    :class="{ 'mm-active': menu.routeName === route.name }"
                    class="tw-py-1"
                  >
                    <a
                      @click="router.push({ name: menu.routeName })"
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
          <div
            class="app-version tw-mt-auto tw-mx-6 tw-mb-3 theme-lg:tw-pb-16 xl:tw-pb-0 tw-text-center tw-text-pri-100 tw-text-xs"
          >
            Modgut Corporate Partner System<br />
            App Version: {{ APP_VERSION }}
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
<style scoped>
.mobile-nav {
  @apply tw-flex tw-flex-col tw-h-auto tw-p-3 tw-gap-3 theme-lg:tw-flex-row theme-lg:tw-p-0 theme-lg:tw-gap-0 theme-lg:tw-mx-3;
}
.mobile-nav-content {
  @apply tw-flex tw-items-center tw-justify-center tw-w-full tw-border-b tw-border-zinc-500 tw-pb-3 theme-lg:tw-justify-start theme-lg:tw-border-b-0 theme-lg:tw-pb-0 theme-lg:tw-w-auto;
}
</style>
<script setup lang="ts">
import { watch, onMounted, ref, computed } from 'vue'
import { accountAuthStore } from '@/stores/auth'
import { getDisplayRoles, getSystemRoles } from '@/utils/profile'

import './js/demo'
import './js/scrollbar'

import NotificationCenter from './components/NotificationCenter.vue'
import UserDropdown from './components/UserDropdown.vue'
import LocaleSwitch from '@/components/built-in/LocaleSwitch.vue'
import PartnerLogo from '@/components/built-in/PartnerLogo.vue'
import CurrentAffiliateTag from '@/components/built-in/CurrentAffiliateTag.vue'
import Badge from 'primevue/badge'
import Menu from 'primevue/menu'

// Apply behavior of sidebar menus
// @ts-ignore
import app from './js/app'
// @ts-ignore
import sidebar from './js/sidebar'
// @ts-ignore
import { registerPersistMetisMenu } from './modules/persistMenu'

import { IMainNavigation } from '@/types'
import { APP_VERSION } from '@/stores/system'
import sidebarMenus from './configs/sidebarMenus.json'

// Route Watcher

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRoute, useRouter } from 'vue-router'
const route = useRoute()
const router = useRouter()

import { useName } from '@/composables/name'
const { getFullname } = useName()

onMounted(() => {
  app()
  sidebar()
  registerPersistMetisMenu('data-nav-group')
})

// Sidebar Menu --------------------------------------------------

import { partnerStore } from '@/stores/partner'
import { checkSinglePartner } from '@/utils/partner'

function checkPermissions(routeName: string) {
  /**
   * Check if the user has permission to access the route
   * @param routeName: string
   * @returns boolean
   */
  try {
    const destination = router.getRoutes().find((route) => route.name === routeName)
    // 1: Check partner configuration, disable group-type menu(s) for single-type partner
    const isGroupRoute = destination?.meta?.isGroup as boolean
    if (checkSinglePartner(partnerStore.value) && isGroupRoute) return false
    // 2: Check permission list
    const permissionList = destination?.meta?.permissions as string[]
    if (!permissionList) return true
    if (permissionList.length)
      return accountAuthStore.permissions.some((perm: string) => permissionList.includes(perm))
    return true
  } catch (error) {}
}

// On route change, close sidebar and dropdowns
watch(
  () => route.fullPath,
  () => {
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
    const dropdownElements = document.querySelectorAll('.rm-pointers')
    dropdownElements.forEach((e) => {
      isActive = e.classList.contains('show')
      if (isActive) e.classList.remove('show')
    })
  }
)

// ---------------------------------------------------------------

// Display Role Menu ---------------------------------------------

import { AFFILIATE_ROLES, PARTNER_ROLES } from '@/defaults'

const rolesByType = computed(() => {
  const roles = accountAuthStore.roles
  const partnerRoles = roles.filter((role) => PARTNER_ROLES.includes(role.system_role))
  const affiliateRoles = roles.filter((role) => AFFILIATE_ROLES.includes(role.system_role))
  return { partnerRoles, affiliateRoles }
})

const numberOfPartnerRole = computed(
  () => getSystemRoles(accountAuthStore).filter((role) => PARTNER_ROLES.includes(role)).length
)
const numberOfAffiliateRole = computed(
  () => getSystemRoles(accountAuthStore).filter((role) => AFFILIATE_ROLES.includes(role)).length
)

const roleListItems = ref([
  {
    label: t('title.partner'),
    class: numberOfPartnerRole.value === 0 ? 'tw-hidden' : 'tw-show;',
    items: rolesByType.value.partnerRoles,
  },
  {
    label: t('title.affiliate'),
    class: numberOfAffiliateRole.value === 0 ? 'tw-hidden' : 'tw-show;',
    items: rolesByType.value.affiliateRoles,
  },
])

const roleList = ref()
const toggleRoleList = (event: any) => roleList.value.toggle(event)

// ----------------------------------------------------------------
</script>
