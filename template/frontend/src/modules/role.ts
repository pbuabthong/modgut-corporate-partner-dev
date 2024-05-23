import { getCSRFConfig } from '@/utils/auth'
import axios from 'axios'

let IS_ROLE_LOADED = false

export const ROLE_IDS = {
  'Super Super Admin': 1,
  'Super Admin': 2,
  'Admin': 3,
  'Site Admin': 4,
  'Doctor': 5,
  'Nurse': 6,
}

async function getRoleIDs() {
  try {
    if (IS_ROLE_LOADED) return
    const result = await axios.get('/api/staff_account/role/ids', getCSRFConfig())
    Object.assign(ROLE_IDS, result.data)
    console.log('Role IDs loaded:', ROLE_IDS)
    IS_ROLE_LOADED = true
  } catch (error) {
    console.error('Cannot get role IDs, default role IDs will be used', error)
  }
}

getRoleIDs()
