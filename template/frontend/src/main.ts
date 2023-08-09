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
// PrimeVue
import 'primevue/resources/primevue.min.css'
import 'primeicons/primeicons.css'
import './assets/theme-nhealth.css'
import './assets/custom-primevue.css'
// Custom CSS
import './assets/style.css'

const app = createApp(App)

// PrimeVue Components
import Tooltip from 'primevue/tooltip'
app.directive('tooltip', Tooltip)

app.use(i18n).use(router).mount('#app')
