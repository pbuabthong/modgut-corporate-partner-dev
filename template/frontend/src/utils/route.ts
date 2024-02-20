import { NavigationGuardNext, RouteLocationNormalized } from 'vue-router'

import { accountAuthStore } from '@/stores/auth'
import { getPartnerConfig } from '@/stores/partner'

export async function kitRegistrationRouteGuard(
  to: RouteLocationNormalized,
  _: RouteLocationNormalized,
  next: NavigationGuardNext
) {
  /**
   * Route Guard for Kit Registration, only allow access if affiliate_id is set
   * @params to: RouteLocationNormalized
   * @params _: RouteLocationNormalized
   * @params next: NavigationGuardNext
   * @returns void
   */
  if (accountAuthStore.affiliate) next()
  else if (to.name !== 'register') next({ name: 'register' })
  else next()
}

// Route Config ---------------------------------------------

function setWebTitle(to: RouteLocationNormalized, slug: string) {
  /**
   * Set web title
   * @params to: RouteLocationNormalized
   * @params slug: string
   * @returns void
   */
  window.document.title = to.meta.title ? `${slug} - ${to.meta.title}` : slug
}

export async function setWebConfig(to: RouteLocationNormalized) {
  /**
   * Get web config and setup the web
   * @params to: RouteLocationNormalized
   * @returns void
   */
  const partnerConfig = await getPartnerConfig()
  if (!partnerConfig) return
  setWebTitle(to, partnerConfig.domain_slug)
}

// -----------------------------------------------------------
