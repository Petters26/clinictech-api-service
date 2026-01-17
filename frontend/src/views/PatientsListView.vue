<script setup>
import { ref, onMounted } from "vue"
import { Loader2 } from "lucide-vue-next"
// import api from "@/client/api"

/* =========================
   STATE
========================= */

const loading = ref(true)

const patients = ref([])

/* =========================
   MOCK DATA (OpenAPI-based)
========================= */

const mockPatients = [
  {
    id: 1,
    nombre: "Juan Pérez",
    telefono: "0414-1234567",
    cedula: "V-12345678",
    telegram_user_id: "123456789",
  },
  {
    id: 2,
    nombre: "María González",
    telefono: null,
    cedula: "V-87654321",
    telegram_user_id: null,
  },
  {
    id: 3,
    nombre: "Carlos Rodríguez",
    telefono: "0424-9876543",
    cedula: null,
    telegram_user_id: "987654321",
  },
]

/* =========================
   FETCH DATA
========================= */
const fetchPatients = async () => {
  loading.value = true

  // 🔧 Mock temporal
  setTimeout(() => {
    patients.value = mockPatients
    loading.value = false
  }, 600)

  /*
  // 🔌 API REAL (cuando CORS esté listo)
  try {
    const res = await api.get("/api/v1/patients/")
    patients.value = res.data
  } catch (err) {
    console.error("Error fetching patients", err)
  } finally {
    loading.value = false
  }
  */
}

onMounted(fetchPatients)
</script>

<template>
  <div class="space-y-6">
    <!-- HEADER -->
    <div class="flex justify-between items-center">
      <h1 class="text-xl font-semibold text-slate-900 flex items-center gap-2">
        <Loader2 v-if="loading" class="animate-spin" />
        Pacientes
      </h1>

      <button
        class="bg-primary text-white text-sm px-4 py-2 rounded-xl hover:opacity-90 transition"
      >
        + Nuevo paciente
      </button>
    </div>

    <!-- TABLE (DESKTOP) -->
    <div class="hidden md:block bg-white rounded-2xl shadow overflow-hidden">
      <table class="w-full text-sm">
        <thead class="bg-slate-50 text-slate-600">
          <tr>
            <th class="px-4 py-3 text-left">Nombre</th>
            <th class="px-4 py-3 text-left">Cédula</th>
            <th class="px-4 py-3 text-left">Teléfono</th>
            <th class="px-4 py-3 text-left">Telegram</th>
          </tr>
        </thead>

        <tbody>
          <tr
            v-for="patient in patients"
            :key="patient.id"
            class="border-t hover:bg-slate-50"
          >
            <td class="px-4 py-3 font-medium">
              {{ patient.nombre }}
            </td>
            <td class="px-4 py-3">
              {{ patient.cedula ?? "—" }}
            </td>
            <td class="px-4 py-3">
              {{ patient.telefono ?? "—" }}
            </td>
            <td class="px-4 py-3">
              {{ patient.telegram_user_id ?? "—" }}
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- MOBILE CARDS -->
    <div class="grid grid-cols-1 gap-4 md:hidden">
      <div
        v-for="patient in patients"
        :key="patient.id"
        class="bg-white rounded-2xl shadow p-4 space-y-1"
      >
        <p class="font-semibold">{{ patient.nombre }}</p>
        <p class="text-xs text-slate-500">
          Cédula: {{ patient.cedula ?? "—" }}
        </p>
        <p class="text-xs text-slate-500">
          Teléfono: {{ patient.telefono ?? "—" }}
        </p>
        <p class="text-xs text-slate-500">
          Telegram: {{ patient.telegram_user_id ?? "—" }}
        </p>
      </div>
    </div>
  </div>
</template>
