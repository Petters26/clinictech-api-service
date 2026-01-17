<script setup>
import { ref, computed, watch } from "vue"
import { RouterView, RouterLink, useRoute, useRouter } from "vue-router"
import {
  LayoutDashboard,
  Accessibility,
  CalendarDays,
  LogOut,
  ChevronDown,
  Menu,
  X,
  Users,
} from "lucide-vue-next"
import { Button } from "@/components/ui/button"

const route = useRoute()
const router = useRouter()

const isSidebarOpen = ref(false)
</script>

<template>
  <div class="h-screen bg-slate-100 flex overflow-hidden">
    <!-- OVERLAY (solo móvil) -->
    <div
      v-if="isSidebarOpen"
      class="fixed inset-0 bg-black/40 z-30 md:hidden"
      @click="isSidebarOpen = false"
    />

    <!-- SIDEBAR -->
    <aside
      class="fixed z-40 inset-y-0 left-0 w-64 bg-white border-r flex flex-col transform transition-transform duration-200 md:static md:translate-x-0 md:flex h-screen overflow-y-auto"
      :class="{
        '-translate-x-full md:translate-x-0': !isSidebarOpen,
        'translate-x-0': isSidebarOpen,
      }"
    >
      <div class="p-6 border-b flex items-center justify-between">
        <div>
          <h2 class="text-xl font-bold text-teal-700">Admin Dashboard</h2>
        </div>

        <!-- Cerrar en móvil -->
        <Button
          class="md:hidden text-slate-500"
          variant="outline"
          @click="isSidebarOpen = false"
        >
          <X class="w-5 h-5" />
        </Button>
      </div>

      <!-- NAV -->
      <nav class="flex-1 p-4 space-y-1">
        <!-- Resumen -->
        <RouterLink
          to="/admin/"
          class="flex items-center gap-3 px-3 py-2 rounded-lg text-slate-600 hover:bg-slate-100"
          active-class="bg-slate-100 text-slate-900 font-medium"
          @click="isSidebarOpen = false"
        >
          <LayoutDashboard class="w-4 h-4" />
          Resumen
        </RouterLink>

        <!-- Pacientes -->
        <RouterLink
          to="/admin/patients"
          class="flex items-center gap-3 px-3 py-2 rounded-lg text-slate-600 hover:bg-slate-100"
          active-class="bg-slate-100 text-slate-900 font-medium"
          @click="isSidebarOpen = false"
        >
          <Accessibility class="w-4 h-4" />
          Pacientes
        </RouterLink>

        <!-- Doctores -->
        <RouterLink
          to="/admin/doctors"
          class="flex items-center gap-3 px-3 py-2 rounded-lg text-slate-600 hover:bg-slate-100"
          active-class="bg-slate-100 text-slate-900 font-medium"
          @click="isSidebarOpen = false"
        >
          <Users class="w-4 h-4" />
          Doctores
        </RouterLink>

        <!--Citas -->
        <RouterLink
          to="/admin/appointments"
          class="flex items-center gap-3 px-3 py-2 rounded-lg text-slate-600 hover:bg-slate-100"
          active-class="bg-slate-100 text-slate-900 font-medium"
          @click="isSidebarOpen = false"
        >
          <CalendarDays class="w-4 h-4" />
          CItas
        </RouterLink>
      </nav>

      <div class="p-4 border-t">
        <Button class="w-full mb-2" @click="router.push('/login')">
          <LogOut class="w-4 h-4 mr-2" />
          Cerrar Sesión
        </Button>
      </div>
    </aside>

    <!-- CONTENT -->
    <div class="flex-1 flex flex-col overflow-y-auto">
      <!-- TOP BAR -->
      <header class="bg-white border-b p-4 flex items-center justify-between">
        <div class="flex items-center gap-3">
          <!-- BOTÓN MOBILE -->
          <Button
            class="md:hidden text-slate-600"
            variant="outline"
            @click="isSidebarOpen = true"
          >
            <Menu class="w-6 h-6" />
          </Button>

          <h1 class="text-lg font-semibold text-teal-700">ClinicTech</h1>
        </div>

        <span class="text-sm text-slate-500">
          <!-- {{ userStore.user?.email }} -->
          Usuario
        </span>
      </header>

      <!-- PAGE -->
      <main class="p-6">
        <RouterView v-slot="{ Component }">
          <transition name="page" mode="out-in">
            <component :is="Component" />
          </transition>
        </RouterView>
      </main>
    </div>
  </div>
</template>

<style scoped>
.page-enter-active,
.page-leave-active {
  transition: all 0.3s ease;
}

.page-enter-from {
  opacity: 0;
  transform: translateX(16px);
}

.page-leave-to {
  opacity: 0;
  transform: translateX(-16px);
}

@media (prefers-reduced-motion: reduce) {
  .page-enter-active,
  .page-leave-active {
    transition: none;
  }
}
</style>
