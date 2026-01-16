<script setup>
import { ref, onMounted } from "vue"
import axios from "axios"
import { toast } from "vue-sonner"

import {
  Accessibility,
  Users,
  Calendar as CalendarIcon,
  Loader2,
} from "lucide-vue-next"

/* =========================
   STATE
========================= */

const loading = ref(false)
const patientsCount = ref(0)
const doctorsCount = ref(0)
const pendingAppointments = ref(0)

/* =========================
   FETCH DATA
========================= */
const fetchData = async () => {
  loading.value = true

  try {
    const [patientsRes, doctorsRes] = await Promise.all([
      axios.get("http://localhost:8000/api/v1/patients/"),
      axios.get("http://localhost:8000/api/v1/doctors/"),
    ])

    patientsCount.value = patientsRes.data.length
    doctorsCount.value = doctorsRes.data.length
    pendingAppointments.value = 0
  } catch (error) {
    console.error("Error cargando resumen:", error)
    toast.error(`Error cargando resumen: ${error.message}`, {
      position: "bottom-right",
      duration: 5000,
      style: {
        backgroundColor: "var(--destructive)",
        color: "#fff",
        border: "none",
      },
    })
  } finally {
    loading.value = false
  }
}

onMounted(fetchData)
</script>

<template>
  <div class="space-y-6">
    <!-- HEADER -->
    <div class="flex justify-between items-center">
      <h1 class="text-xl font-semibold text-slate-900">
        <Loader2 v-if="loading" class="animate-spin mr-2 inline" /> Resumen
      </h1>
    </div>

    <!-- STATS -->
    <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
      <div class="bg-white rounded-2xl p-4 shadow flex gap-3">
        <Accessibility class="text-primary" />
        <div>
          <p class="text-xs text-slate-500">Pacientes</p>
          <p class="font-semibold text-lg">{{ patientsCount }}</p>
        </div>
      </div>

      <div class="bg-white rounded-2xl p-4 shadow flex gap-3">
        <Users class="text-amber-500" />
        <div>
          <p class="text-xs text-slate-500">Doctores</p>
          <p class="font-semibold text-lg">
            {{ doctorsCount }}
          </p>
        </div>
      </div>

      <div class="bg-white rounded-2xl p-4 shadow flex gap-3">
        <CalendarIcon class="text-green-600" />
        <div>
          <p class="text-xs text-slate-500">Citas pendientes</p>
          <p class="font-semibold text-lg">{{ pendingAppointments }}</p>
        </div>
      </div>
    </div>
  </div>
</template>
