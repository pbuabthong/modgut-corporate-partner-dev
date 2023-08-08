import { createRouter, createWebHistory } from 'vue-router'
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
          component: () => import('./views/Home.vue'),
          meta: { title: 'Home' },
        },
        {
          path: '',
          redirect: { name: 'projects' },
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
  next()
})

export default router
