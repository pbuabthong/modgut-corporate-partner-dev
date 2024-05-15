import axios from 'axios'

export let APP_VERSION = "0.0.0"

export async function readAppVersion() {
  // Read app version from the file stored in the public folder
  const result = await axios.get('/public/version.txt', { responseType: 'text' })
  APP_VERSION = result.data
}