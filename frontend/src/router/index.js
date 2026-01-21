import { createRouter, createWebHistory } from "vue-router"
import HomeView from "@/views/HomeView.vue"

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: "/",
      name: "home",
      component: HomeView,
    },
    {
      path: "/login",
      name: "login",
      component: () => import("../views/LoginVIew.vue"),
    },
    {
      path: "/admin",
      component: () => import("../layouts/admin_dashboard_base.vue"),
      children: [
        {
          path: "",
          name: "dashboard",
          component: () => import("../views/ResumeView.vue"),
        },
        {
          path: "patients",
          name: "patients",
          component: () => import("../views/PatientsListView.vue"),
        },
        {
          path: "doctors",
          name: "doctors",
          component: () => import("../views/DoctorsListView.vue"),
        },
        {
          path: "appointments",
          name: "appointments",
          component: () => import("../views/AppointmentsView.vue"),
        },
      ],
    },
  ],
})

export default router
