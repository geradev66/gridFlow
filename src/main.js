import { createPinia } from 'pinia';
import { createApp } from 'vue';
import App from './App.vue';
import router from './router';

import Aura from '@primeuix/themes/aura';
import PrimeVue from 'primevue/config';
import ConfirmationService from 'primevue/confirmationservice';
import ToastService from 'primevue/toastservice';
import Swal from 'sweetalert2'


import '@/assets/styles.scss';
import '@/assets/tailwind.css';
import 'vue3-toastify/dist/index.css';

const app = createApp(App);
const pinia = createPinia();
app.use(pinia);
app.use(router);
app.use(PrimeVue, {
    theme: {
        preset: Aura,
        options: {
            darkModeSelector: '.app-dark'
        }
    }
});
app.use(ToastService);
app.use(ConfirmationService);

document.documentElement.style.setProperty('--p-primary-color', '#00bcff');
document.documentElement.style.setProperty('--p-primary-500', '#00bcff');

app.mount('#app');

import { useAuthStore } from './store/auth.js';
const auth = useAuthStore();
if (localStorage.getItem('token')) {
    auth.startAutoLogoutTimer();
}
