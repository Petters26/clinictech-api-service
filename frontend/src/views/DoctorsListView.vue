<script setup>
import { ref, onMounted } from "vue"
import { Loader2, UserRoundPlus } from "lucide-vue-next"
import { Button } from "@/components/ui/button"
import api from "@/client/api"

/* =========================
   STATE
========================= */

const loading = ref(true)
const doctors = ref([])

/* =========================
   MOCK DATA (OpenAPI-based)
========================= */

const mockDoctors = [
  {
    id: 1,
    nombre: "Dr. Luis Fernández",
    especialidad_id: 3,
  },
  {
    id: 2,
    nombre: "Dra. Ana Martínez",
    especialidad_id: 1,
  },
  {
    id: 3,
    nombre: "Dr. Carlos Méndez",
    especialidad_id: 2,
  },
]

/* =========================
   FETCH DATA
========================= */
const fetchDoctors = async () => {
  loading.value = true

  // 🔧 Mock temporal
  //setTimeout(() => {
  //  doctors.value = mockDoctors
  //  loading.value = false
  //}, 600)

  // 🔌 API REAL (cuando CORS esté listo)
  try {
    const res = await api.get("/api/v1/doctors/")
    doctors.value = res.data
  } catch (err) {
    console.error("Error fetching doctors", err)
  } finally {
    loading.value = false
  }
}

onMounted(fetchDoctors)
</script>

<template>
  <div class="space-y-6">
    <!-- HEADER -->
    <div class="flex justify-between items-center">
      <h1 class="text-xl font-semibold text-slate-900 flex items-center gap-2">
        <Loader2 v-if="loading" class="animate-spin" />
        Doctores
      </h1>

      <!-- <Button> <UserRoundPlus /> Nuevo doctor </Button> -->
    </div>

    <!-- TABLE (DESKTOP) -->
    <div class="hidden md:block bg-white rounded-2xl shadow overflow-hidden">
      <table class="w-full text-sm">
        <thead class="bg-slate-50 text-slate-600">
          <tr>
            <th class="px-4 py-3 text-left">Nombre</th>
            <th class="px-4 py-3 text-left">Especialidad</th>
          </tr>
        </thead>

        <tbody>
          <tr
            v-for="doctor in doctors"
            :key="doctor.id"
            class="border-t hover:bg-slate-50"
          >
            <td class="px-4 py-3 font-medium">
              {{ doctor.nombre }}
            </td>
            <td class="px-4 py-3">
              Especialidad #{{ doctor.especialidad_id }}
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- MOBILE CARDS -->
    <div class="grid grid-cols-1 gap-4 md:hidden">
      <div
        v-for="doctor in doctors"
        :key="doctor.id"
        class="bg-white rounded-2xl shadow p-4 space-y-1"
      >
        <p class="font-semibold">{{ doctor.nombre }}</p>
        <p class="text-xs text-slate-500">
          Especialidad: #{{ doctor.especialidad_id }}
        </p>
      </div>
    </div>
  </div>
</template>
