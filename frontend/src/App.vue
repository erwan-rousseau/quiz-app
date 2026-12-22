<script setup>
import { useRoute } from 'vue-router'
const route = useRoute()
</script>

<template>
  <header class="nav" :class="{ dark: route.name === 'quiz' }">
    <RouterLink to="/" class="logo">DUSK</RouterLink>
    <RouterLink to="/admin" class="admin-link">Admin</RouterLink>
  </header>
  <RouterView />
</template>

<style scoped>
.nav { display: flex; justify-content: space-between; align-items: center; }
.admin-link { font: 700 16px var(--font-main); color: var(--ink); }
.nav.dark { animation: nav-dim 2.2s ease-in-out both; }
.nav.dark .logo, .nav.dark .admin-link { animation: logo-dim 2.2s ease-in-out both; }
@keyframes nav-dim { from { background: var(--amber); } to { background: #000; } }
@keyframes logo-dim { from { color: var(--ink); } to { color: var(--amber); } }
</style>