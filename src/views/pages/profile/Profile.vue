<script setup>
import { useAuthStore } from '@/store/auth';
import { useToast } from 'primevue/usetoast';
import { onMounted, onUnmounted, ref } from 'vue';
import { useRouter } from 'vue-router';
const date = ref();

const auth = useAuthStore();
const router = useRouter();
const toast = useToast();

const loading = ref(false);
const currentImageUrl = ref(null);
const previewUrl = ref(null);
const form = ref({
    user: { username: '' },
    email: '',
    address: '',
    full_name: '',
    phone: '',
    birth_date: '',
    imagen: null
});

function onFileChange(e) {
    const file = e.target.files && e.target.files[0];
    form.value.imagen = file || null;
    if (previewUrl.value) {
        URL.revokeObjectURL(previewUrl.value);
    }
    previewUrl.value = file ? URL.createObjectURL(file) : null;
}

function onSelect(e) {
    const file = e.files && e.files[0];
    form.value.imagen = file || null;
    if (previewUrl.value) {
        URL.revokeObjectURL(previewUrl.value);
    }
    previewUrl.value = file ? URL.createObjectURL(file) : null;
}

async function onUpload(e) {
    const file = e.files && e.files[0];
    if (!file) return;
    loading.value = true;
    try {
        await auth.updateMyProfile({ imagen: file });
        toast.add({ severity: 'info', summary: 'Éxito', detail: 'Foto actualizada', life: 3000 });
        await loadProfile();
    } finally {
        loading.value = false;
    }
}

async function loadProfile() {
    loading.value = true;
    try {
        const data = await auth.getMyProfile();

        form.value.user = data.user || { username: data.username || '' };
        form.value.email = data.correo || data.email || (data.user && data.user.email) || '';
        form.value.full_name = data.nombre || data.nombre_completo || `${(data.first_name || '').trim()} ${(data.last_name || '').trim()}`.trim();
        form.value.address = data.domicilio || '';
        form.value.phone = data.telefono || data.phone || '';
        form.value.birth_date = data.fecha_nacimiento || data.birth_date || '';
        currentImageUrl.value = data.imagen_url || data.imagen || null;
    } finally {
        loading.value = false;
    }
}

async function save() {
    loading.value = true;
    try {
        await auth.updateMyProfile({
            nombre: form.value.full_name,
            correo: form.value.email,
            domicilio: form.value.address,
            telefono: form.value.phone,
            fecha_nacimiento: form.value.birth_date,
            imagen: form.value.imagen
        });
    } finally {
        loading.value = false;
    }
}

onMounted(loadProfile);
onUnmounted(() => {
    if (previewUrl.value) URL.revokeObjectURL(previewUrl.value);
});
</script>

<template>
    <div class="px-6">
        <div class="card gap-4" >
            <div class="font-semibold text-center mb-4 text-3xl mt-8">Perfil de usuario: {{ form.full_name }}</div>
            <form @submit.prevent="save" class="flex flex-col gap-6">
                <div class="col-span-12 md:col-span-4 flex flex-col items-center gap-4">
                    <div class="text-lg text-surface-500">Foto actual</div>
                    <img v-if="currentImageUrl" :src="currentImageUrl" alt="Foto de perfil" class="w-32 h-32 rounded-full object-cover border" />
                    <div v-else class="w-32 h-32 rounded-full bg-surface-200 dark:bg-surface-700 flex items-center justify-center text-surface-500">Sin foto</div>
                    <div v-if="previewUrl" class="text-sm text-surface-500">Vista previa</div>
                    <img v-if="previewUrl" :src="previewUrl" alt="Vista previa" class="w-32 h-32 rounded-full object-cover border" />
                    <div class="w-full">
                        <Toast />
                        <FileUpload mode="basic" name="imagen" :customUpload="true" accept="image/*" :maxFileSize="1000000" :auto="true" chooseLabel="Browse" @select="onSelect" @upload="onUpload" />
                    </div>
                </div>
                <div class="col-span-12 md:col-span-8">
                    <div class="grid grid-cols-12 gap-4">
                        <div class="col-span-12 md:col-span-6">
                            <label class="block mb-2">Nombre completo</label>
                            <InputText v-model="form.full_name" class="w-full" readonly />
                        </div>
                        <div class="col-span-12 md:col-span-6">
                            <label class="block mb-2">E-mail</label>
                            <InputText v-model="form.email" type="email" class="w-full" />
                        </div>

                        <div class="col-span-12 md:col-span-6">
                            <label class="block mb-2">Dirección</label>
                            <InputText v-model="form.address" class="w-full" />
                        </div>
                        <div class="col-span-12 md:col-span-6">
                            <label class="block mb-2">Teléfono</label>
                            <InputText v-model="form.phone" class="w-full" />
                        </div>
                        <div class="col-span-12 md:col-span-6">
                            <label class="block mb-2">Fecha de nacimiento</label>

                            <DatePicker v-model="form.birth_date" format="dd-MM-yyyy" class="w-full" readonly="" />
                        </div>
                    </div>
                    <div class="mt-6 flex justify-end gap-2">
                        <Button type="submit" :disabled="loading" label="Guardar" />
                        <Button type="button" class="p-button-secondary" label="Cancelar" @click="router.push('/')" />
                    </div>
                </div>
            </form>
        </div>
        <p class="text-lg text-surface-500">Nota: Al guardar foto de perfil favor de refrescar la página para ver los cambios.</p>
    </div>
    <div v-if="loading" class="fixed inset-0 flex items-center justify-center bg-black/10"></div>
</template>

<style scoped>
.card {
    padding: 3rem;
    border-radius: 12px;
    box-shadow: 0 3px 15px rgba(0, 0, 0, 0.08);
}
</style>
