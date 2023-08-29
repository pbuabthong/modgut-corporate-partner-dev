import { createRouter, createWebHistory } from 'vue-router'
import i18n from './i18n'
import metadata from '@/configs/metadata.json'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      component: () => import('./templates/main/Main.vue'),
      children: [
        {
          path: 'home',
          name: 'home',
          component: () => import('./views/home/Home.vue'),
          meta: { title: 'Home' },
        },
        // Affiliate Routes
        {
          path: '/affiliates',
          name: 'affiliates',
          component: () => import('./views/affiliates/Affiliates.vue'),
          meta: { title: 'Affiliates' },
        },
        {
          path: '/affiliate/add',
          name: 'addAffiliate',
          component: () => import('./views/affiliate-form/AffiliateForm.vue'),
          meta: { title: 'Add new Affiliate' },
        },
        {
          path: '/affiliate/edit/:id',
          name: 'editAffiliate',
          component: () => import('./views/affiliate-form/AffiliateForm.vue'),
          meta: { title: 'Edit Affiliate', isForm: true },
        },
        // Kit Routes
        {
          path: '/kits',
          name: 'kits',
          component: () => import('./views/kits/Kits.vue'),
          meta: { title: 'Kits' },
        },
        {
          path: '/order/info/:id',
          name: 'orderInfo',
          component: () => import('./views/order-info/OrderInfo.vue'),
          meta: { title: 'Order Info' },
        },
        // Account Routes
        {
          path: '/accounts',
          name: 'accounts',
          component: () => import('./views/accounts/Accounts.vue'),
          meta: { title: 'Accounts' },
        },
        {
          path: '/account/add',
          name: 'addAccount',
          component: () => import('./views/account-form/AccountForm.vue'),
          meta: { title: 'Add new Account Account' },
        },
        {
          path: '/account/edit/:id',
          name: 'editAccount',
          component: () => import('./views/account-form/AccountForm.vue'),
          meta: { title: 'Edit Account Account', isForm: true },
        },
        // Customer Routes
        {
          path: '/customers',
          name: 'customers',
          component: () => import('./views/customers/Customers.vue'),
          meta: { title: 'Customers' },
        },
        {
          path: '/customer/info/:id',
          name: 'customerInfo',
          component: () => import('./views/customer-info/CustomerInfo.vue'),
          meta: { title: 'Customer Info' },
        },
        // User Profile Routes
        {
          path: '/profile',
          name: 'profile',
          component: () => import('./views/profile/Profile.vue'),
          meta: { title: 'Profile' },
        },
        {
          path: '/profile/edit',
          name: 'editProfile',
          component: () => import('./views/profile/Profile.vue'),
          meta: { title: 'Edit Profile', isForm: true },
        },
        // TODO: Remove
        {
          path: 'component-preview',
          name: 'component-preview',
          component: () => import('./views/component-preview/ComponentPreview.vue'),
          meta: { title: 'Component Preview' },
        },
        {
          path: '/:pathMatch(.*)*',
          redirect: { name: 'component-preview' },
        },
      ],
    },
    {
      path: '/',
      component: () => import('./templates/auth/Auth.vue'),
      children: [
        {
          path: '',
          redirect: { name: 'login' },
        },
      ],
    },
    {
      path: '/:pathMatch(.*)*',
      redirect: { name: 'login' },
    },
  ],
})

// Before the route is resolved (Global)
router.beforeEach((to, from, next) => {
  // Handle unsave changes
  if (from.meta.isDirty) {
    next(false)
    return location.href = to.fullPath
  }
  // Assign web title
  const TITLE = `Modgut | ${metadata.name}`
  window.document.title = to.meta.title ? `${TITLE} - ${to.meta.title}` : TITLE
  // Locale
  const SUPPORTED_LOCALES = ['en', 'th']
  let locale = localStorage.getItem('locale') || 'en'
  if (!SUPPORTED_LOCALES.includes(locale)) locale = 'en'
  i18n.global.locale.value = locale as 'en' | 'th'
  next()
})

export default router
