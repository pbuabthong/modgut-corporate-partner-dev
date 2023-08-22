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
          meta: { title: 'Edit Affiliate' },
        },
        // Kit Routes
        {
          path: '/kits',
          name: 'kits',
          component: () => import('./views/kits/Kits.vue'),
          meta: { title: 'Kits' },
        },
        // User Routes
        {
          path: '/users',
          name: 'users',
          component: () => import('./views/users/Users.vue'),
          meta: { title: 'Users' },
        },
        {
          path: '/user/add',
          name: 'addUser',
          component: () => import('./views/user-form/UserForm.vue'),
          meta: { title: 'Add new User Account' },
        },
        {
          path: '/user/edit/:id',
          name: 'editUser',
          component: () => import('./views/user-form/UserForm.vue'),
          meta: { title: 'Edit User Account' },
        },
        // Customer Routes
        {
          path: '/customers',
          name: 'customers',
          component: () => import('./views/customers/Customers.vue'),
          meta: { title: 'Customers' },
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
          meta: { title: 'Edit Profile' },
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

router.beforeEach((to, _, next) => {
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
