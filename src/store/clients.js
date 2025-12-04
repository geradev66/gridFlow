import { defineStore } from 'pinia';
import { ref } from 'vue';
import axios from 'axios';
import { toast } from 'vue3-toastify';

export const useClientsStore = defineStore('clientsStore', () => {
    const clients = ref([]);
    const client = ref(null);
    const loading = ref(false);
    const error = ref(null);

    const api = axios.create({
        baseURL: 'http://127.0.0.1:8000/api'
    });

    async function fetchClients() {
        loading.value = true;
        error.value = null;
        try {
            const res = await api.get('/clientes');
            clients.value = res.data;
        } catch (err) {
            error.value = 'Error al obtener los clientes';
        } finally {
            loading.value = false;
        }
    }

    async function fetchClient(id) {
        loading.value = true;
        error.value = null;

        try {
            const res = await api.get(`/clientes/${id}/`);
            client.value = res.data;
        } catch (err) {
            error.value = 'Error al obtener al cargar cliente';
        } finally {
            loading.value = false;
        }
    }

    async function createClient(data) {
        loading.value = true;
        error.value = null;
        try {
            const res = await api.post('/clientes/', data);
            client.value = res.data;
            toast.success('Cliente creado con éxito');
        } catch (err) {
            error.value = 'Error al crear el cliente';
            toast.error('Error al crear el cliente');
        } finally {
            loading.value = false;
        }
    }

    async function updateClient(id, data) {
        loading.value = true;
        error.value = null;
        try {
            const res = await api.put(`/clientes/${id}/`, data);
            client.value = res.data;
            const i = clients.value.findIndex((item) => item.id === id);
            if (i !== -1) {
                clients.value[i] = res.data;
            }
            toast.success('Cliente actualizado con éxito');
        } catch (err) {
            error.value = 'Error al actualizar el cliente';
            toast.error('Error al actualizar el cliente');
        } finally {
            loading.value = false;
        }
    }

    async function deleteClient(id) {
        loading.value = true;
        error.value = null;
        try {
            await api.delete(`/clientes/${id}/`);
            clients.value = clients.value.filter((item) => item.id !== id);
            toast.success('Cliente eliminado con éxito');
        } catch (err) {
            error.value = 'Error al eliminar el cliente';
            toast.error('Error al eliminar el cliente');
        } finally {
            loading.value = false;
        }
    }

    return {
        clients,
        client,
        loading,
        error,
        fetchClients,
        fetchClient,
        createClient,
        updateClient,
        deleteClient
    };
});
