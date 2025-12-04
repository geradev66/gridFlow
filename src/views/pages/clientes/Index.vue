<script setup>
import DynamicDataTable from '@/components/DynamicDataTable.vue';
import { onMounted, ref } from 'vue';
import { useRouter } from 'vue-router';
import { useClientsStore } from '../../../store/clients';
import Swal from 'sweetalert2'




const router = useRouter();
const store = useClientsStore();

onMounted(() => {
    store.fetchClients();
});

const headers = ref([
    { title: 'ID', key: 'id' },
    { title: 'Nombre', key: 'name' },
    { title: 'Correo', key: 'email' },
    { title: 'Teléfono', key: 'phone' }
]);

function editUser(user) {
    router.push(`/main/clientes/${user.id}/edit`);
}

async function deleteUser(user) {
  const result = await Swal.fire({
    title: '¿Estás seguro?',
    text: '¡No podrás revertir esto!',
    icon: 'warning',
    showCancelButton: true,
    confirmButtonText: 'Sí, eliminar',
    cancelButtonText: 'Cancelar',
  });

  if (result.isConfirmed) {
    try {
      await store.deleteClient(user.id); // Llama al store para eliminar
      Swal.fire('Eliminado!', 'El cliente ha sido eliminado.', 'success');
    } catch (err) {
      Swal.fire('Error', 'No se pudo eliminar el cliente', 'error');
    }
  }
}

</script>

<template>
    <div class="flex justify-between items-center gap-4">
        <h2 class="text-3xl font-bold  text-center text-red-400">Clientes</h2>
        <button class="bg-emerald-500 text-white px-4 py-2 rounded-md border-0 text-1xl cursor-pointer" @click="router.push('/main/clientes/create')">Agregar clientes</button>
    </div>

    <DynamicDataTable :headers="headers" :items="store.clients" @edit="editUser" @delete="deleteUser" />
</template>
