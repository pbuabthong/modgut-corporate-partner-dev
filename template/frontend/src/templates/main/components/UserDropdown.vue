<template>
  <div class="btn-group d-flex">
    <a
      data-toggle="dropdown"
      aria-haspopup="true"
      aria-expanded="false"
      class="p-0 btn tw-truncate"
    >
      <i class="d-inline d-lg-none fas fa-user fa-lg text-white" style="opacity: 0.75"></i>
      <i class="fa fa-angle-down ml-2 opacity-8" style="color: white; cursor: pointer"></i>
    </a>
    <div
      class="rm-pointers dropdown-menu dropdown-menu-right p-0 mx-0 mt-4 widget-wide tw-w-96 tw-rounded-3xl tw-top-60 theme-lg:tw-top-0 tw-left-auto tw-mr-10 theme-lg:tw-mr-0 theme-lg:tw-inset-0"
    >
      <div class="dropdown-menu-header tw-rounded-3xl m-0">
        <div class="dropdown-menu-header-inner p-0 tw-rounded-3xl">
          <div class="menu-header-content text-left tw-bg-pri-900 p-4 tw-rounded-t-3xl">
            <div class="widget-content p-0">
              <div class="widget-content-wrapper">
                <div class="widget-content-left pr-4">
                  <div class="widget-heading">
                    {{ getFullname(accountAuthStore) }}
                  </div>
                  <div class="widget-subheading">{{ getDisplayRoles(accountAuthStore)[0] }}</div>
                </div>
                <div class="widget-content-right">
                  <a href="/api/auth/logout">
                    <button @click="logout" class="btn btn-light tw-text-pri-900 tw-rounded-xl">
                      {{ t('navbar.dropdown.logout') }}
                    </button>
                  </a>
                </div>
              </div>
            </div>
          </div>
          <div class="tw-bg-white tw-text-black tw-text-sm tw-rounded-b-3xl">
            <div
              v-for="(menu, index) in menus"
              @click="router.push({ name: menu.pathName })"
              :key="`m${index}`"
              :class="{ 'tw-rounded-b-3xl': index + 1 === menus.length }"
              class="tw-p-6 tw-flex tw-items-center hover:tw-bg-slate-100 tw-duration-150 tw-cursor-pointer"
            >
              <span class="tw-w-8">
                <i :class="menu.icon" class="tw-text-lg"></i>
              </span>
              {{ t(menu.title) }}
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
<script lang="ts" setup>
import { reactive } from 'vue'
import axios from 'axios'

import { accountAuthStore, cleanAccountAuthStore } from '@/stores/auth'
import { getDisplayRoles } from '@/utils/profile'

import { useI18n } from 'vue-i18n'
const { t } = useI18n()

import { useRouter } from 'vue-router'
const router = useRouter()

import { useName } from '@/composables/name'
const { getFullname } = useName()

const menus = reactive([
  { title: 'navbar.dropdown.profile', icon: 'fa-solid fa-id-card-clip', pathName: 'profile' },
  { title: 'navbar.dropdown.changePassword', icon: 'fa-solid fa-key', pathName: 'changePassword' },
])

async function logout() {
  try {
    await axios.get('/api/auth/logout')
    cleanAccountAuthStore()
  } catch (error) {
    console.error(error)
  }
}
</script>
