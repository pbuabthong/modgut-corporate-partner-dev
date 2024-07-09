import axios from 'axios'
import { ref } from 'vue'

export const APP_VERSION = ref("0.0.0")

export async function readAppVersion() {
  // Read app version from the file stored in the public folder
  const result = await axios.get('/version.txt', { responseType: 'text' })
  APP_VERSION.value = result.data
}