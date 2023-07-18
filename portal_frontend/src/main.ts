import { createApp } from 'vue'
import router from './router'
import App from './App.vue'

// Bootstrap
import 'bootstrap/dist/js/bootstrap.bundle'
// Custom CSS
import './style.css'

createApp(App).use(router).mount('#app')
