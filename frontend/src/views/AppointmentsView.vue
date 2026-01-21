<script setup>
import { ref } from "vue"
import { Loader2, UserRoundPlus, Pencil } from "lucide-vue-next"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from "@/components/ui/dialog"
import {
  Select,
  SelectContent,
  SelectGroup,
  SelectItem,
  SelectLabel,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select"
import { toast } from "vue-sonner"
import api from "@/client/api"

/* ejemplo de cita:
[
  {
    "id": 0,
    "paciente_id": 0,
    "medico_id": 0,
    "fecha_hora": "2026-01-20T23:43:17.889Z",
    "motivo": "string",
    "estado": "string"
  }
]
*/

/* =========================
   STATE
========================= */
const loading = ref(false)
const searchQuery = ref("")

const appointments = ref([])

const appointmentStatus = ref("")

/* =========================
   METHODS
========================= */
const searchAppointments = async (patientId) => {
  loading.value = true
  try {
    // Lógica para buscar citas por ID de paciente
    const res = await api.get(`/api/v1/appointments/${patientId}`)
    appointments.value = res.data
  } catch (error) {
    toast.error("Error al buscar citas: " + error.message, {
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

const updateAppointmentStatus = async (appointmentId) => {
  try {
    await api.patch(`/api/v1/appointments/${appointmentId}/estado`, {
      estado: appointmentStatus.value,
    })
    toast.success("Estado de la cita actualizado exitosamente", {
      duration: 5000,
    })
    // Refrescar la lista de citas después de la actualización
    searchAppointments(searchQuery.value)
  } catch (error) {
    toast.error("Error al actualizar el estado de la cita: " + error.message, {
      duration: 5000,
      style: {
        backgroundColor: "var(--destructive)",
        color: "#fff",
        border: "none",
      },
    })
  }
}
</script>

<template>
  <div class="space-y-6">
    <!-- HEADER -->
    <div class="flex justify-between items-center">
      <h1 class="text-xl font-semibold text-slate-900 flex items-center gap-2">
        <Loader2 v-if="loading" class="animate-spin" />
        Citas
      </h1>

      <!-- <Button> <UserRoundPlus /> Nuevo doctor </Button> -->
    </div>

    <!-- Buscador de citas (ingresa id de paciente)- shadcn-vue -->
    <div class="grid gap-2 md:w-1/3">
      <Label for="search-appointment">Buscar Citas por ID de Paciente</Label>
      <Input
        id="search-appointment"
        name="search-appointment"
        placeholder="Ingresa el ID del paciente"
        v-model="searchQuery"
      />

      <Button @click="searchAppointments(searchQuery)">
        <UserRoundPlus class="mr-2 h-4 w-4" /> Buscar Citas
      </Button>
    </div>

    <!-- lista de citas encontradas (card con la data) -->
    <div class="bg-white rounded-2xl shadow">
      <table class="w-full text-sm">
        <thead class="bg-slate-50 text-slate-600">
          <tr>
            <th class="px-4 py-3 text-left">ID Paciente</th>
            <th class="px-4 py-3 text-left">ID Medico</th>
            <th class="px-4 py-3 text-left">Fecha</th>
            <th class="px-4 py-3 text-left">Motivo</th>
            <th class="px-4 py-3 text-left">Estado</th>
            <th class="px-4 py-3 text-left">Acciones</th>
          </tr>
        </thead>

        <tbody>
          <tr
            v-for="appointment in appointments"
            :key="appointment.id"
            class="border-t hover:bg-slate-50"
          >
            <td class="px-4 py-3 font-medium">
              {{ appointment.paciente_id }}
            </td>
            <td class="px-4 py-3">
              {{ appointment.medico_id }}
            </td>
            <td class="px-4 py-3">
              {{ appointment.fecha_hora }}
            </td>
            <td class="px-4 py-3">
              {{ appointment.motivo }}
            </td>
            <td class="px-4 py-3">
              {{ appointment.estado }}
            </td>
            <td class="px-4 py-3">
              <Dialog>
                <form>
                  <DialogTrigger as-child>
                    <Button>
                      <Pencil class="h-4 w-4" />
                    </Button>
                  </DialogTrigger>
                  <DialogContent class="sm:max-w-[425px]">
                    <DialogHeader>
                      <DialogTitle>Actualizar estado de la cita</DialogTitle>
                      <DialogDescription>
                        Modifica el estado de la cita según sea necesario.
                      </DialogDescription>
                    </DialogHeader>
                    <div class="grid gap-4">
                      <div class="grid gap-3">
                        <Select v-model="appointmentStatus">
                          <SelectTrigger>
                            <SelectValue placeholder="Selecciona un estado" />
                          </SelectTrigger>
                          <SelectContent>
                            <SelectItem value="PENDIENTE">
                              PENDIENTE
                            </SelectItem>
                            <SelectItem value="CONFIRMADA">
                              CONFIRMADA
                            </SelectItem>
                            <SelectItem value="CANCELADA">
                              CANCELADA
                            </SelectItem>
                            <SelectItem value="FINALIZADA">
                              FINALIZADA
                            </SelectItem>
                          </SelectContent>
                        </Select>
                      </div>
                    </div>
                    <DialogFooter>
                      <Button
                        type="submit"
                        @click="updateAppointmentStatus(appointment.id)"
                      >
                        Actualizar
                      </Button>
                    </DialogFooter>
                  </DialogContent>
                </form>
              </Dialog>
            </td>
          </tr>
          <tr
            v-if="appointments.length === 0"
            colspan="6"
            class="text-center py-4"
          >
            No hay informacion
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>
