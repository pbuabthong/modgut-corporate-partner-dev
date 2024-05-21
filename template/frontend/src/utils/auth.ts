import axios from 'axios'
import Cookies from 'js-cookie'

import { IAccountAuthStore, IAccountProfile } from '@/types/data'
import { accountAuthStore } from '@/stores/auth'
import { getSystemRoles } from './profile'
import { ROLE_PRIORITY } from '@/defaults/account'

const CSRF_KEY = import.meta.env.VITE_CSRF_TOKEN_NAME

// Get CSRF token from cookie
export function getCSRFConfig(additionalConfig: Object = {}) {
  const token = Cookies.get(CSRF_KEY)
  const config = {
    headers: { 'X-CSRFToken': token },
    xsrfCookieName: CSRF_KEY,
    xsrfHeaderName: 'X-CSRFToken',
    withCredentials: true,
    ...additionalConfig,
  }
  return config
}

// Request for CSRF Token
export async function getCSRFToken() {
  try {
    // Getting CSRF Token if not exist
    if (Cookies.get(CSRF_KEY)) return
    await axios.get('/api/auth/csrf')
  } catch (error) {
    console.error('Failed to get CSRF Token:', error)
  }
}

// Get account info of current user
export async function getAccountInfo() {
  try {
    // Getting CSRF Token if not exist
    if (!Cookies.get(CSRF_KEY)) await getCSRFToken()
    // Getting account info
    const result = await axios.get('/api/staff_account/info/current', getCSRFConfig())
    return result.data as IAccountAuthStore
  } catch (error) {
    console.error(error)
    return null
  }
}

export function checkRightToAccess(permissions: string[], all: boolean = false) {
  if (permissions.length === 0) return true // No permission required
  // Check if user has any/all of the required permissions
  const accountPermissions = accountAuthStore.permissions
  if (all) {
    return permissions.every((permission) => accountPermissions.includes(permission))
  }
  return permissions.some((permission) => accountPermissions.includes(permission))
}

export function hasHigherRole(compareAccount: IAccountProfile) {
  const account = accountAuthStore
  // Return false if account is not logged in
  if (!account) return false

  // Check if account has higher role
  const currentSystemRoles = getSystemRoles(accountAuthStore)
  const compareSystemRoles = getSystemRoles(compareAccount)
  const currentPriority = currentSystemRoles.map((role) => ROLE_PRIORITY.indexOf(role))
  const comparePriority = compareSystemRoles.map((role) => ROLE_PRIORITY.indexOf(role))
  return Math.min(...currentPriority) < Math.min(...comparePriority)
}
