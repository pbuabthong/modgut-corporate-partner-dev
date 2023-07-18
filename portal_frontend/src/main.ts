import { createApp } from 'vue'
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
// Custom CSS
import './style.css'

createApp(App).use(router).mount('#app')
