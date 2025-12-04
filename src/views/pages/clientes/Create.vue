<script setup>
import Card from 'primevue/card';
import { useRouter } from 'vue-router';
import { useClientsStore } from '../../../store/clients';
import { ref } from 'vue';



const clientsStore = useClientsStore();
const router = useRouter();
 const form = ref({
    name: '',
    email: '',
    phone: ''
 });


async function createClient() {
    await clientsStore.createClient(form.value);
}





</script>

<template>
    <div class="flex justify-center flex-col items-center gap-4"> 
        <h2 class="text-3xl font-bold  text-center text-red-400">Crear cliente</h2>
        <button type="button" class="w-md px-4 py-2 bg-emerald-500 text-white rounded-md border-0 text-1xl cursor-pointer mb-4" @click="router.push('/main/clientes')">Regresar</button>
    </div>
    
        <div class="flex justify-center items-center">
        <Card class="w-lg">
        <template #content>
            <form @submit.prevent="createClient">
            <div class="grid grid-cols-1 gap-4 border-red-500 p-4">
                <div class="w-md">
                    <label for="name">Nombre</label>
                    <input id="name" type="text" class="w-full p-2 border border-gray-300 rounded-md" v-model="form.name" />
                </div>
                <div class="w-md">
                    <label for="email" class="mt-6">Email</label>
                    <input id="email" type="email" class="w-full p-2 border border-gray-300 rounded-md" v-model="form.email" />
                </div>
                <div class="w-md">
                    <label for="phone" class="mt-6">Teléfono</label>
                    <input id="phone" type="text" class="w-full p-2 border border-gray-300 rounded-md" v-model="form.phone" />
                </div>
                <div class="acciones flex justify-end items-center gap-4">
                    <button type="submit" class="w-md p-2 bg-blue-500 text-white rounded-md">Crear</button>
                    <button type="button" class="w-md p-2 bg-red-500 text-white rounded-md" @click="router.push('/main/clientes')">Cancelar</button>
                </div>
            </div>
        </form>
        </template>
    </Card>
</div>
</template>
