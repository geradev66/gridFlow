import AppLayout from '@/layout/AppLayout.vue';
import { createRouter, createWebHistory } from 'vue-router';

const router = createRouter({
    history: createWebHistory(),
    routes: [
        {
            path: '/',
            component: AppLayout,
            meta: { requiresAuth: true },
            children: [
                {
                    path: '/',
                    name: 'dashboard',
                    component: () => import('@/views/pages/Empty.vue')
                },
                {
                    path: '/main/clientes',
                    name: 'mainClientes',
                    component: () => import('@/views/pages/clientes/Index.vue')
                },
                {
                    path: '/main/profile',
                    name: 'mainProfile',
                    component: () => import('@/views/pages/profile/Profile.vue')
                },
                {
                    path: '/main/clientes/create',
                    name: 'mainClientesCreate',
                    component: () => import('@/views/pages/clientes/Create.vue')
                },
                {
                    path: '/main/clientes/:id/edit',
                    name: 'mainClientesEdit',
                    component: () => import('@/views/pages/clientes/Edit.vue')
                }
            ]
        }, //ruta publica login
        {
            path: '/login',
            name: 'login',
            component: () => import('@/views/pages/auth/Login.vue')
        }
    ]
});

// Navegación global para proteger rutas
router.beforeEach((to, from, next) => {
    const isAuthenticated = !!localStorage.getItem('token');
    if (to.name === 'login' && isAuthenticated) {
        next({ path: '/' });
        return;
    }
    if (to.meta.requiresAuth && !isAuthenticated) {
        next({ name: 'login' });
        return;
    }
    next();
});

export default router;
