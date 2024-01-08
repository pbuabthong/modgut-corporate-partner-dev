import { accountAuthStore } from '@/stores/auth'
import { NavigationGuardNext, RouteLocationNormalized } from 'vue-router'

// Route Guard for Kit Registration, only allow access if affiliate_id is set
export async function kitRegistrationRouteGuard(
  to: RouteLocationNormalized,
  _: RouteLocationNormalized,
  next: NavigationGuardNext
) {
  if (accountAuthStore.affiliate_id) next()
  else if (to.name !== 'register') next({ name: 'register' })
  else next()
}
