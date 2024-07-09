import { createApp } from 'vue'
import i18n from './i18n'
import router from './router'
import App from './App.vue'

// Font Awesome
import '@fortawesome/fontawesome-free/js/all'
// Pixeden Stroke
import 'pixeden-stroke-7-icon/pe-icon-7-stroke/dist/pe-icon-7-stroke.min.css'
// Linearicons
import '@icon/linearicons/linearicons.css'
// Ionicons
import 'ionicons/css/ionicons.min.css'
// Bootstrap
import 'bootstrap/dist/js/bootstrap.bundle'
// TailwindCSS
import './assets/tailwind.css'
// PrimeVue
import PrimeVue from 'primevue/config'
import './assets/theme-modgut.css'
import 'primevue/resources/primevue.min.css'
import 'primeicons/primeicons.css'
import './assets/custom-primevue.css'
// Custom CSS
import './assets/custom.css'

// Load Application Version
import { readAppVersion } from '@/stores/system'
readAppVersion()

const app = createApp(App)

// PrimeVue Components
import Tooltip from 'primevue/tooltip'
import ToastService from 'primevue/toastservice'
app.directive('tooltip', Tooltip)
app.use(ToastService)

// Custom Components
import Button from './components/Button.vue'
import InputBox from './components/InputBox.vue'
app.component('Button', Button)
app.component('InputBox', InputBox)

// Axios Interceptors
import setupAxiosInterceptors from '@/utils/axios'
setupAxiosInterceptors()

app.use(i18n)
app.use(router)
app.use(PrimeVue)
app.mount('#app')
