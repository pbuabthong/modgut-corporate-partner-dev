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
