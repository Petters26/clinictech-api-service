<script setup>
import { Button } from "@/components/ui/button"

import { useRouter } from "vue-router"
const router = useRouter()

const redirectToLogin = () => {
  router.push("/login")
}
</script>

<template>
  <div class="home">
    <h1 class="text-3xl font-bold">🚀 ClinicTech: Dashboard Inicial</h1>
    <p>El frontend está corriendo correctamente en Docker.</p>
    <Button @click="redirectToLogin" class="mt-4">Iniciar sesión</Button>
  </div>
</template>

<style scoped>
.home {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100vh;
  font-family: sans-serif;
  color: #2c3e50;
}
</style>
