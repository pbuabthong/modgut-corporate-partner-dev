import axios from 'axios'
import { ref } from 'vue'

export const APP_VERSION = ref("0.0.0")

export async function readAppVersion() {
  // Read app version from the file stored in the public folder
  const result = await axios.get('/api/app-version/current')
  console.log('App Version:', result.data.version)
  APP_VERSION.value = result.data.version
}