import { createRouter, createWebHistory } from 'vue-router'

import i18n from './i18n'
import { checkRightToAccess, getAccountInfo, getCSRFToken } from './utils/auth'
import { getDefaultLandingRoute, kitRegistrationRouteGuard, setWebConfig } from './utils/route'
import { checkSinglePartner } from './utils/partner'

import { accountAuthStore } from './stores/auth'
import { partnerStore, refreshPartnerStore } from './stores/partner'
import { clearRegistrationStoreAndPersist } from './stores/kitRegistration'
import { getSystemRoles } from './utils/profile'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    // Standard Routes
    {
      path: '/',
      component: () => import('./templates/main/Main.vue'),
      children: [
        {
          path: 'dashboard',
          name: 'dashboard',
          component: () => import('./views/dashboard/Dashboard.vue'),
          meta: { title: 'Dashboard', permissions: ['custom_view_dashboard'] },
        },
        // Affiliate Routes
        {
          path: 'affiliates',
          name: 'affiliates',
          component: () => import('./views/affiliates/Affiliates.vue'),
          meta: { title: 'Affiliates', permissions: ['custom_view_affiliate'], isGroup: true },
        },
        {
          path: 'affiliate/add',
          name: 'addAffiliate',
          component: () => import('./views/affiliate-form/AffiliateForm.vue'),
          meta: { title: 'Add new Affiliate', permissions: ['create_affiliate'], isGroup: true },
        },
        {
          path: 'affiliate/info/:id',
          name: 'viewAffiliate',
          component: () => import('./views/affiliate-info/AffiliateInfo.vue'),
          meta: { title: 'View Affiliate', permissions: ['custom_view_affiliate'], isGroup: true },
        },
        {
          path: 'affiliate/edit/:id',
          name: 'editAffiliate',
          component: () => import('./views/affiliate-form/AffiliateForm.vue'),
          meta: { title: 'Edit Affiliate', permissions: ['edit_affiliate'], isGroup: true },
        },
        // Kit Routes
        {
          path: 'kits',
          name: 'kits',
          component: () => import('./views/kits/Kits.vue'),
          meta: { title: 'Kits', permissions: ['view_test_kit'] },
        },
        {
          path: 'kit/info/:code',
          name: 'kitInfo',
          component: () => import('./views/kit-info/KitInfo.vue'),
          meta: { title: 'Kit Information', permissions: ['view_test_kit'], section: 'kits' },
        },
        // Account Routes
        {
          path: 'accounts',
          name: 'accounts',
          component: () => import('./views/accounts/Accounts.vue'),
          meta: { title: 'Accounts', permissions: ['view_staff_account'] },
        },
        {
          path: 'account/add',
          name: 'addAccount',
          component: () => import('./views/account-form/AccountForm.vue'),
          meta: { title: 'Add new Account', permissions: ['create_staff_account'] },
        },
        {
          path: 'account/info/:id',
          name: 'account',
          component: () => import('./views/profile/Profile.vue'),
          meta: { title: 'View Account', permissions: ['view_staff_account'] },
        },
        {
          path: 'account/edit/:id',
          name: 'editAccount',
          component: () => import('./views/profile/Profile.vue'),
          meta: {
            title: 'Edit Account',
            permissions: ['edit_staff_account'],
            isForm: true,
          },
        },
        // Customer Routes
        {
          path: 'customers',
          name: 'customers',
          component: () => import('./views/customers/Customers.vue'),
          meta: { title: 'Customers', permissions: ['custom_view_customer'] },
        },
        {
          path: 'customer/info/:id',
          name: 'customerInfo',
          component: () => import('./views/customer-info/CustomerInfo.vue'),
          meta: { title: 'Customer Info', permissions: ['custom_view_customer'] },
        },
        {
          path: 'customer/edit/:id',
          name: 'editCustomerInfo',
          component: () => import('./views/customer-form/CustomerForm.vue'),
          meta: { title: 'Customer Info', permissions: ['edit_customer'] },
        },
        // User Profile Routes
        {
          path: 'profile',
          name: 'profile',
          component: () => import('./views/profile/Profile.vue'),
          meta: { title: 'Profile' },
        },
        {
          path: 'profile/edit',
          name: 'editProfile',
          component: () => import('./views/profile/Profile.vue'),
          meta: {
            title: 'Edit Profile',
            isForm: true,
            permissions: ['edit_profile', 'edit_staff_account'],
          },
        },
        // Change Password
        {
          path: 'change-password',
          name: 'changePassword',
          component: () => import('./views/change-password/ChangePassword.vue'),
          meta: { title: 'Change Password', isForm: true },
        },
        // Web Config
        {
          path: 'setting',
          name: 'setting',
          component: () => import('./views/setting/Setting.vue'),
          meta: {
            title: 'Setting',
            permissions: [
              'view_web_config',
              'edit_web_config',
              'custom_view_display_role',
              'edit_display_role',
            ],
          },
        },
        {
          path: 'setting/edit',
          name: 'editSetting',
          component: () => import('./views/setting/Setting.vue'),
          meta: {
            title: 'Edit Setting',
            permissions: ['edit_web_config'],
          },
        },
        {
          path: 'report/:uidb64',
          name: 'report',
          component: () => import('./views/report-view/ReportView.vue'),
          meta: { title: 'Report' },
        },
        // Error Routes
        {
          path: '404',
          name: '404',
          component: () => import('./views/error/404.vue'),
        },
      ],
    },
    // Login Routes
    {
      path: '/',
      component: () => import('./templates/auth/Auth.vue'),
      children: [
        {
          path: 'login',
          name: 'login',
          component: () => import('./views/login/Login.vue'),
          meta: { title: 'Login' },
        },
        {
          path: 'login/otp',
          name: 'loginOTP',
          component: () => import('./views/login-otp/LoginOTP.vue'),
          meta: { title: 'LoginOTP' },
        },
      ],
    },
    // Kit Registration Routes
    {
      path: '/register/',
      component: () => import('./templates/light/Light.vue'),
      meta: { permissions: ['create_test_kit'], storeToClear: ['kit'] },
      beforeEnter: kitRegistrationRouteGuard,
      children: [
        {
          path: '',
          name: 'register',
          component: () => import('./views/register/Register.vue'),
          meta: {
            title: 'Choose Registration Type',
            permissions: ['create_test_kit'], // Use by main navigation menu
            showCurrentRegistration: true,
          },
        },
        {
          path: 'age-range',
          name: 'ageRange',
          component: () => import('./views/register-age-range/RegisterAgeRange.vue'),
          meta: {
            title: 'Register New Customer',
            permissions: ['create_customer'],
            showCurrentRegistration: true,
          },
        },
        {
          path: 'new/adult',
          name: 'registerNewAdult',
          component: () => import('./views/register-new/RegisterNew.vue'),
          meta: {
            title: 'Register New Customer',
            permissions: ['create_customer'],
            showCurrentRegistration: true,
          },
        },
        {
          path: 'new/minor',
          name: 'registerNewMinor',
          component: () => import('./views/register-new/RegisterNew.vue'),
          meta: {
            title: 'Register New Customer',
            permissions: ['create_customer'],
            showCurrentRegistration: true,
          },
        },
        {
          path: 'new/parent',
          name: 'registerNewParent',
          component: () => import('./views/register-new/RegisterNew.vue'),
          meta: {
            title: 'Register New Customer',
            permissions: ['create_customer'],
            showCurrentRegistration: true,
          },
        },
        {
          path: 'new/minor/existing/parent/basic-info/:pid',
          name: 'registerNewMinorBasicInfo',
          component: () => import('./views/customer-basic-info/CustomerBasicInfo.vue'),
          meta: { title: 'Customer Basic Info', showCurrentRegistration: true },
        },
        {
          path: 'existing',
          name: 'registerExisting',
          component: () => import('./views/register-existing/RegisterExisting.vue'),
          meta: { title: 'Choose Existing Customer', showCurrentRegistration: true },
        },
        {
          path: 'existing/customer/view/basic-info/:cid',
          name: 'viewCustomerBasicInfo',
          component: () => import('./views/customer-basic-info/CustomerBasicInfo.vue'),
          meta: { title: 'Customer Basic Info', showCurrentRegistration: true },
        },
        {
          path: 'existing/customer/basic-info/:cid',
          name: 'registerCustomerBasicInfo',
          component: () => import('./views/customer-basic-info/CustomerBasicInfo.vue'),
          meta: { title: 'Customer Basic Info', showCurrentRegistration: true },
        },
        {
          path: 'consent',
          name: 'consentTypes',
          component: () => import('./views/consent-types/ConsentTypes.vue'),
          meta: {
            title: 'Choose Consent Method',
            showCurrentRegistration: true,
            floatCurrentRegistration: true,
          },
        },
        {
          path: 'consent/request',
          name: 'consentRequest',
          component: () => import('./views/consent-request/ConsentRequest.vue'),
          meta: {
            title: 'Request for Consent',
            showCurrentRegistration: true,
            floatCurrentRegistration: true,
          },
        },
        {
          path: 'consent/request/alternative',
          name: 'consentAlternative',
          component: () => import('./views/consent-alternative/ConsentAlternative.vue'),
          meta: {
            title: 'Other Consent Method',
            showCurrentRegistration: true,
            floatCurrentRegistration: true,
          },
        },
        {
          path: 'consent/print',
          name: 'consentPrint',
          component: () => import('./views/consent-print/ConsentPrint.vue'),
          meta: { title: 'Print Consent', showCurrentRegistration: true },
        },
        {
          path: 'consent/preview',
          name: 'consentPreview',
          component: () => import('./views/consent-print/ConsentPrint.vue'),
          meta: { title: 'Preview Consent', showCurrentRegistration: true },
        },
        {
          path: 'kit',
          name: 'registerKit',
          component: () => import('./views/register-kit/RegisterKit.vue'),
          meta: { title: 'Register Test Kit', showCurrentRegistration: true },
        },
        {
          path: 'kit/confirm',
          name: 'registerKitConfirmProfile',
          component: () => import('./views/register-confirm/RegisterConfirm.vue'),
          meta: { title: 'Confirm Profile', showCurrentRegistration: true },
        },
        {
          path: 'kit/complete',
          name: 'registerKitComplete',
          component: () => import('./views/register-complete/RegisterComplete.vue'),
          meta: { title: 'Registration Complete', showCurrentRegistration: true },
        },
        {
          path: 'questionnaire',
          name: 'registerQuestionnaire',
          component: () => import('./views/register-questionnaire/RegisterQuestionnaire.vue'),
          meta: { title: 'Questionnaire', showCurrentRegistration: true },
        },
        {
          path: 'parent',
          name: 'parentTypes',
          component: () => import('./views/parent-types/ParentTypes.vue'),
          meta: {
            title: 'Choose Parent Account',
            showCurrentRegistration: true,
            floatCurrentRegistration: true,
          },
        },
      ],
    },
    // Kit Registration Routes from QR Code
    {
      path: '/tube',
      redirect: { name: 'register' },
    },
    // Consent Routes
    {
      path: '/consent/',
      component: () => import('./templates/light/Light.vue'),
      children: [
        {
          path: 'give/:uidb64/:token/:contact/:consent_method/:staff_id/:ws_token',
          name: 'customerGiveConsent',
          component: () => import('./views/consent-give/ConsentGive.vue'),
          meta: { title: 'Give Consent', cannotExit: true },
        },
        {
          path: 'withdraw/:uidb64/:token/:contact/:consent_method/:staff_id/:ws_token',
          name: 'customerWithdrawConsent',
          component: () => import('./views/consent-withdraw/ConsentWithdraw.vue'),
          meta: { title: 'Withdraw Consent', cannotExit: true },
        },
        {
          path: 'view/:customer_id',
          name: 'viewCustomerConsent',
          component: () => import('./views/consent-view/ConsentView.vue'),
          meta: { title: 'View Consent', cannotExit: true },
        },
      ],
    },
    {
      path: '/:pathMatch(.*)*',
      redirect: { name: '404', params: {} },
    },
  ],
})

// Constants
const SUPPORTED_LOCALES = ['en', 'th']
const NO_AUTH_ROUTE_NAMES = [
  'viewCustomerConsent',
  'customerGiveConsent',
  'customerWithdrawConsent',
]

// Before the route is resolved (Global)
router.beforeEach(async (to, from, next) => {

  /**
   * Setup web configuration
   */

  await setWebConfig(to)

  // Set localization
  let locale = localStorage.getItem('locale') || 'en'
  if (!SUPPORTED_LOCALES.includes(locale)) locale = 'en'
  i18n.global.locale.value = locale as 'en' | 'th'

  /**
   * Clear the stored or persisted data from specific routes
   */

  const fromToClear = (from.meta.storeToClear as string[]) || []
  const toToClear = (to.meta.storeToClear as string[]) || []

  // Find the difference between the two arrays
  const toClear = fromToClear.filter((value) => !toToClear.includes(value))

  // Clear the store if the route is different
  if (toClear.length) {
    toClear.forEach((storeName: string) => {
      if (storeName === 'kit') return clearRegistrationStoreAndPersist()
    })
  }

  /**
   * Check partner access right
   */

  // P1: Check if the partner is a single partner and try to access group page
  if (partnerStore.value.id === null) await refreshPartnerStore()
  const isSinglePartner = checkSinglePartner(partnerStore.value)
  if (isSinglePartner && to.meta.isGroup) return next({ name: '404' })

  // Disable Qusetionnaire
  const isQuestionnairePage = to.name === 'kitInfo' && to.query.section === 'questionnaire'
  if (isQuestionnairePage && !partnerStore.value.C1_is_lifestyle_questionnaire_required) {
    return next({ name: '404' })
  }

  /**
   * Check user authentication and permissions
   */

  // U1: For Page that not need to authenticate.
  if (NO_AUTH_ROUTE_NAMES.includes(to.name as string)) {
    await getCSRFToken()
    return next()
  }

  const accountInfo = await getAccountInfo()
  if (accountInfo) Object.assign(accountAuthStore, accountInfo)
  const defaultLandingRoute = accountInfo ? getDefaultLandingRoute(getSystemRoles(accountAuthStore)[0]) : '404'
  
  // U2: For Page that need to authenticate.
  const destination = to.path === '/home' ? undefined : to.fullPath
  if (!accountInfo && !['login', 'loginOTP'].includes(to.name as string)) {
    return next({ name: 'login', query: { next: destination } })
  }
  if (accountInfo && ['login', 'loginOTP'].includes(to.name as string)) {
    return next({ name: defaultLandingRoute })
  }

  // U3: Check if the user has the required permission
  const requiredPermissions = (to.meta.permissions as string[]) || []
  const allowAccess = checkRightToAccess(requiredPermissions)

  if (allowAccess) {
    if (to.path === '/') return next({ name: defaultLandingRoute })
    next()
  } else {
    next({ name: '404' })
  }

})

export default router
