<script setup>
import { ref, onMounted } from "vue"
import { Loader2, Accessibility } from "lucide-vue-next"
import { Button } from "@/components/ui/button"
import {
  Dialog,
  DialogClose,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from "@/components/ui/dialog"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { toast } from "vue-sonner"
import api from "@/client/api"

/* =========================
   STATE
========================= */

const loading = ref(true)

const patients = ref([])

const newPatientForm = ref({
  nombre: "",
  cedula: "",
  telefono: "",
  telegram_user_id: "",
})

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
  //setTimeout(() => {
  //  patients.value = mockPatients
  //  loading.value = false
  //}, 600)

  //🔌 API REAL (cuando CORS esté listo)
  try {
    const res = await api.get("/api/v1/patients/")
    patients.value = res.data
  } catch (err) {
    toast.error(`Error cargando pacientes: ${err.message}`, {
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

const newPatient = async (patientData) => {
  try {
    await api.post("/api/v1/patients/", {
      nombre: patientData.nombre,
      telefono: patientData.telefono,
      cedula: patientData.cedula,
      telegram_user_id: patientData.telegram_user_id,
    })
    fetchPatients()
    toast.success("Paciente creado exitosamente", {
      position: "bottom-right",
      duration: 5000,
    })
    // Reset form
    newPatientForm.value = {
      nombre: "",
      cedula: "",
      telefono: "",
    }
  } catch (err) {
    toast.error(`Error creando paciente: ${err.message}`, {
      position: "bottom-right",
      duration: 5000,
      style: {
        backgroundColor: "var(--destructive)",
        color: "#fff",
        border: "none",
      },
    })
    console.error("Error creating patient", err)
  }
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

      <Dialog>
        <form @submit.prevent="newPatient" autocomplete="off">
          <DialogTrigger as-child>
            <Button> <Accessibility /> Nuevo paciente </Button>
          </DialogTrigger>
          <DialogContent class="sm:max-w-[425px]">
            <DialogHeader>
              <DialogTitle>Nuevo Paciente</DialogTitle>
              <DialogDescription>
                Ingresa la información del nuevo paciente.
              </DialogDescription>
            </DialogHeader>
            <div class="grid gap-4">
              <div class="grid gap-3">
                <Label for="name-1">Nombre</Label>
                <Input
                  id="name-1"
                  name="name"
                  placeholder="Juan Perez"
                  v-model="newPatientForm.nombre"
                />
              </div>
              <div class="grid gap-3">
                <Label for="username-1">Cedula</Label>
                <Input
                  id="username-1"
                  name="username"
                  placeholder="V12345678"
                  v-model="newPatientForm.cedula"
                />
              </div>
              <div class="grid gap-3">
                <Label for="phone-1">Teléfono</Label>
                <Input
                  id="phone-1"
                  name="phone"
                  placeholder="04141234567"
                  v-model="newPatientForm.telefono"
                />
              </div>
              <div class="grid gap-3">
                <Label for="telegram-1">Telegram User ID</Label>
                <Input
                  id="telegram-1"
                  name="telegram"
                  placeholder="123456789"
                  v-model="newPatientForm.telegram_user_id"
                />
              </div>
            </div>
            <DialogFooter>
              <DialogClose as-child>
                <Button variant="outline"> Cancelar </Button>
              </DialogClose>
              <Button @click="newPatient(newPatientForm)">
                Crear Paciente
              </Button>
            </DialogFooter>
          </DialogContent>
        </form>
      </Dialog>
    </div>

    <!-- TABLE (DESKTOP) -->
    <div class="hidden md:block bg-white rounded-2xl shadow overflow-hidden">
      <table class="w-full text-sm">
        <thead class="bg-slate-50 text-slate-600">
          <tr>
            <th class="px-4 py-3 text-left">ID</th>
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
            <td class="px-4 py-3 font-mono text-slate-500">
              {{ patient.id }}
            </td>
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
