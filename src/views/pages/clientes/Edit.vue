<script setup>
import Card from 'primevue/card';
import { useRouter, useRoute } from 'vue-router';
import { useClientsStore } from '../../../store/clients';
import { ref, onMounted } from 'vue';

const router = useRouter();
const route = useRoute();
const clientsStore = useClientsStore();

const id = route.params.id;

const form = ref({
    name: '',
    email: '',
    phone: ''
});

// =============================
// Cargar datos del cliente
// =============================
onMounted(async () => {
    await clientsStore.fetchClient(id);

if (clientsStore.client) {
    form.value = {
        name: clientsStore.client.name,
        email: clientsStore.client.email,
        phone: clientsStore.client.phone
    };
}
});

// =============================
// Actualizar cliente
// =============================
async function updateClient() {
    await clientsStore.updateClient(id, form.value);
}
</script>

<template>
    <div class="flex justify-center flex-col items-center gap-4"> 
        <h2 class="text-3xl font-bold  text-center text-red-400">Editar cliente</h2>
        <button type="button" class="px-4 py-2 bg-emerald-500 text-white rounded-md" 
                @click="router.push('/main/clientes')">
            Regresar
        </button>
    </div>
    
    <div class="flex justify-center items-center">
        <Card class="w-lg">
            <template #content>
                <form @submit.prevent="updateClient">
                    <div class="grid grid-cols-1 gap-4 p-4">
                        <div>
                            <label>Nombre</label>
                            <input v-model="form.name" type="text" 
                                class="w-full p-2 border border-gray-300 rounded-md" />
                        </div>

                        <div>
                            <label>Email</label>
                            <input v-model="form.email" type="email" 
                                class="w-full p-2 border border-gray-300 rounded-md" />
                        </div>

                        <div>
                            <label>Teléfono</label>
                            <input v-model="form.phone" type="text" 
                                class="w-full p-2 border border-gray-300 rounded-md" />
                        </div>

                        <div class="flex justify-end gap-4 mt-4">
                            <button type="submit" class="px-4 py-2 bg-blue-500 text-white rounded-md">
                                Editar
                            </button>
                            <button type="button" class="px-4 py-2 bg-red-500 text-white rounded-md" 
                                @click="router.push('/main/clientes')">
                                Cancelar
                            </button>
                        </div>
                    </div>
                </form>
            </template>
        </Card>
    </div>
</template>
