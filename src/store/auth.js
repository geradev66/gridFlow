// ==========================
// IMPORTS
// ==========================
import axios from 'axios';
import { defineStore } from 'pinia';
import { ref } from 'vue';
import { toast } from 'vue3-toastify';
import router from '../router/index.js';

// ==========================
// AXIOS INSTANCE
// ==========================
const api = axios.create({
    baseURL: 'http://127.0.0.1:8000/api'
});

// Añadir token automáticamente
api.interceptors.request.use((config) => {
    const token = localStorage.getItem('token');
    if (token) config.headers.Authorization = `Bearer ${token}`;
    return config;
});

// ==========================
// AUTH STORE
// ==========================
export const useAuthStore = defineStore('loginStore', () => {
    const user = ref(
        localStorage.getItem('token')
            ? {
                  token: localStorage.getItem('token'),
                  username: localStorage.getItem('username') || ''
              }
            : null
    );

    let sessionTimerId = null;

    function startAutoLogoutTimer(ms = 10 * 60 * 1000) {
        clearAutoLogoutTimer();
        sessionTimerId = setTimeout(() => {
            logout();
        }, ms);
    }

    function clearAutoLogoutTimer() {
        if (sessionTimerId) {
            clearTimeout(sessionTimerId);
            sessionTimerId = null;
        }
    }

    function initActivityListeners() {
        const reset = () => startAutoLogoutTimer();
        const events = ['mousemove', 'keydown', 'click', 'scroll', 'touchstart'];
        events.forEach((ev) => document.addEventListener(ev, reset));
    }

    // LOGIN
    async function login({ username, password }) {
        try {
            const response = await api.post('/token/', {
                username,
                password
            });

            const access = response.data.access;
            const refresh = response.data.refresh;

            localStorage.setItem('token', access);
            localStorage.setItem('refresh_token', refresh);
            localStorage.setItem('username', username);

            api.defaults.headers.common['Authorization'] = 'Bearer ' + access;

            user.value = { token: access, username };

            router.push('/');

            toast.success('Login successful');

            initActivityListeners();
            startAutoLogoutTimer();
        } catch (error) {
            toast.error('Login failed');
        }
    }

    // LOGOUT
    async function logout() {
        localStorage.removeItem('token');
        localStorage.removeItem('refresh_token');
        localStorage.removeItem('username');

        user.value = null;

        clearAutoLogoutTimer();

        router.push('/login');

        setTimeout(() => {
            toast.success('Logout successful');
        }, 300);
    }

    api.interceptors.response.use(
        (resp) => resp,
        async (error) => {
            if (error?.response?.status === 401) {
                await logout();
            }
            return Promise.reject(error);
        }
    );

    // REFRESH TOKEN
    async function refreshAccessToken() {
        try {
            const refresh = localStorage.getItem('refresh_token');

            const response = await api.post('/token/refresh/', {
                refresh
            });

            const newAccess = response.data.access;

            localStorage.setItem('token', newAccess);

            user.value = {
                token: newAccess,
                username: user.value?.username || ''
            };

            toast.success('Token refreshed');
        } catch (error) {
            toast.error('Failed to refresh token');
        }
    }

    async function getMyProfile() {
        const response = await api.get('/my-profile/');
        return response.data;
    }

    async function updateMyProfile(payload) {
        try {
            if (payload && payload.imagen) {
                const form = new FormData();
                Object.keys(payload).forEach((k) => {
                    if (payload[k] !== undefined && payload[k] !== null) form.append(k, payload[k]);
                });
                const response = await api.patch('/my-profile/', form);
                toast.success('Perfil actualizado');
                return response.data;
            } else {
                const response = await api.patch('/my-profile/', payload);
                toast.success('Perfil actualizado');
                return response.data;
            }
        } catch (error) {
            toast.error('Error al actualizar perfil');
            throw error;
        }
    }

    return {
        user,
        login,
        logout,
        refreshAccessToken,
        getMyProfile,
        updateMyProfile,
        startAutoLogoutTimer,
        clearAutoLogoutTimer
    };
});
