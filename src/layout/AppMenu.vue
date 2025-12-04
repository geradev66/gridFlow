<script setup>
import { useAuthStore } from '@/store/auth';
import { ref } from 'vue';

import AppMenuItem from './AppMenuItem.vue';

const auth = useAuthStore();

const model = ref([
    {
        label: 'Home',
        items: [{ label: 'Dashboard', icon: 'pi pi-fw pi-home', to: '/' }]
    },
    {
        label: 'Clientes',
        icon: 'pi pi-fw pi-users',
        items: [
            {
                label: 'Clientes',
                icon: 'pi pi-fw pi-users',
                to: '/main/clientes'
            }
        ]
    },
    {
        label: 'Cuenta',
        items: [
            { label: 'Perfil', icon: 'pi pi-fw pi-user', to: '/main/profile' },
            { label: 'Cerrar sesión', icon: 'pi pi-fw pi-sign-out', command: () => auth.logout() }
        ]
    }
]);
</script>

<template>
    <ul class="layout-menu">
        <template v-for="(item, i) in model" :key="item">
            <app-menu-item v-if="!item.separator" :item="item" :index="i"></app-menu-item>
            <li v-if="item.separator" class="menu-separator"></li>
        </template>
    </ul>
</template>

<style lang="scss" scoped></style>
