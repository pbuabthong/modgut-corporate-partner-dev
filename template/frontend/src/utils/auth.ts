import axios from 'axios'

function getCookie(cname: string) {
  let name = cname + '='
  let ca = document.cookie.split(';')
  for (let i = 0; i < ca.length; i++) {
    let c = ca[i]
    while (c.charAt(0) == ' ') {
      c = c.substring(1)
    }
    if (c.indexOf(name) == 0) return c.substring(name.length, c.length)
  }
  return ''
}

// Get CSRF token from cookie
export function getCSRFConfig() {
  const CSRF_TOKEN_NAME = import.meta.env.VITE_CSRF_TOKEN_NAME || 'csrftoken'
  const config = {
    headers: { 'X-CSRFToken': getCookie(CSRF_TOKEN_NAME) },
    xsrfCookieName: CSRF_TOKEN_NAME,
    xsrfHeaderName: 'X-CSRFToken',
    withCredentials: true,
  }
  return config
}

// Get account info of current user
export async function getAccountInfo() {
  try {
    return (await axios.get('/api/staff_account/info/current', getCSRFConfig())).data
  } catch (error) {
    return false
  }
}
