import { createRouter, createWebHistory } from 'vue-router'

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

export default router
