<script setup>
import { useRoute } from 'vue-router'
const route = useRoute()
</script>

<template>
  <header class="nav" :class="{ dark: route.name === 'quiz' }">
    <RouterLink to="/" class="logo">DUSK</RouterLink>
  </header>
  <RouterView />
</template>

<style scoped>
.nav.dark { animation: nav-dim 2.2s ease-in-out both; }
.nav.dark .logo { animation: logo-dim 2.2s ease-in-out both; }
@keyframes nav-dim { from { background: var(--amber); } to { background: #000; } }
@keyframes logo-dim { from { color: var(--ink); } to { color: var(--amber); } }
</style>