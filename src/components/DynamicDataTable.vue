<script setup>
import { ref, watch } from 'vue';
import DataTable from 'primevue/datatable';
import Column from 'primevue/column';
import Button from 'primevue/button';
import InputText from 'primevue/inputtext';

const props = defineProps({
    headers: {
        type: Array,
        required: true
    },
    items: {
        type: Array,
        default: () => []
    }
});

const emit = defineEmits(['edit', 'delete']);

const search = ref('');
const tableData = ref([]);

watch(
    () => props.items,
    (val) => {
        tableData.value = [...val];
    },
    { immediate: true }
);
</script>

<template>
    <div class="card">
        <!-- 🔍 Buscador global -->
        <div class="flex justify-end mb-3">
            <span class="p-input-icon-left">
                <i class="pi pi-search mr-4" />
                <InputText v-model="search" placeholder="Buscar..." class="w-72" />
            </span>
        </div>

        <!-- 📊 Datatable -->
        <DataTable :value="tableData" paginator :rows="5" dataKey="id" :globalFilterFields="headers.map((h) => h.key)" :filters="{ global: { value: search, matchMode: 'contains' } }" class="p-datatable-sm">
            <!-- 🧩 Columnas dinámicas -->
            <Column v-for="col in headers" :key="col.key" :field="col.key" :header="col.title" sortable />

            <!-- ⚙️ Columna Acciones -->
            <Column header="Acciones" class="text-center">
                <template #body="{ data }">
                    <Button icon="pi pi-pencil" severity="info" rounded class="mr-2" @click="emit('edit', data)" />

                    <Button icon="pi pi-trash" severity="danger" rounded @click="emit('delete', data)" />
                </template>
            </Column>
        </DataTable>
    </div>
</template>

<style scoped>
.card {
    padding: 1rem;
    border-radius: 12px;
    box-shadow: 0 3px 15px rgba(0, 0, 0, 0.08);
}
</style>
