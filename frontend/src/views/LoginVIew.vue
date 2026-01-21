<script setup>
import { ref } from "vue"
import { RouterLink, useRouter } from "vue-router"
import { Loader2 } from "lucide-vue-next"
import { toast } from "vue-sonner"

import { Input } from "@/components/ui/input"
import { Button } from "@/components/ui/button"

import {
  Field,
  FieldGroup,
  FieldLabel,
  FieldError,
} from "@/components/ui/field"

const router = useRouter()

const loading = ref(false)

const form = ref({
  email: "",
  password: "",
})

// data falsa placeholder para iniciar sesion

const credentials = {
  email: "admin@clinictech.com",
  password: "admin123",
}

const submit = async () => {
  loading.value = true

  // Simular tiempo de espera
  await new Promise((resolve) => setTimeout(resolve, 1500))

  if (
    form.value.email !== credentials.email ||
    form.value.password !== credentials.password
  ) {
    toast.error("Credenciales incorrectas", {
      duration: 5000,
      style: {
        backgroundColor: "var(--destructive)",
        color: "#fff",
        border: "none",
      },
    })
    loading.value = false
    return
  } else {
    toast.success("Inicio de sesión exitoso", {
      duration: 3000,
    })

    router.push("/admin/")
  }
}
</script>

<template>
  <div
    class="min-h-screen flex items-center justify-center bg-linear-to-b from-primary to-gray-100 px-4"
  >
    <div class="w-full max-w-md">
      <!-- Header -->
      <div class="mb-8 text-center">
        <h1 class="text-3xl font-bold text-white tracking-tight">ClinicTech</h1>
        <p class="text-slate-300 mt-2 text-sm">
          Accede al panel de administración
        </p>
      </div>

      <!-- Card -->
      <div
        class="bg-white/95 backdrop-blur rounded-2xl shadow-xl p-6 space-y-6"
      >
        <form @submit.prevent="submit" class="space-y-5">
          <FieldGroup>
            <!-- Email -->
            <Field>
              <FieldLabel for="email">Correo</FieldLabel>
              <Input
                id="email"
                type="email"
                v-model="form.email"
                placeholder="correo@email.com"
              />
            </Field>

            <!-- Password -->
            <Field>
              <FieldLabel for="password">Contraseña</FieldLabel>
              <Input
                id="password"
                type="password"
                v-model="form.password"
                placeholder="••••••••"
              />
            </Field>
          </FieldGroup>

          <Button class="w-full" size="lg" :disabled="loading">
            <Loader2 v-if="loading" class="w-4 h-4 mr-2 animate-spin" />
            {{ loading ? "Ingresando..." : "Iniciar sesión" }}
          </Button>
        </form>
      </div>

      <p class="text-center text-xs text-slate-300 mt-6">
        Uso exclusivo del personal de ClinicTech
      </p>
    </div>
  </div>
</template>
