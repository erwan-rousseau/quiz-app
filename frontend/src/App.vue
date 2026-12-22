// Page principale de l'application
<script setup>
import { useRoute, useRouter } from 'vue-router'
import { isLogged, logout } from './api'
const route = useRoute()
const router = useRouter()

function disconnect() {
  logout()
  router.push('/')
}
</script>

<template>
  <header v-if="route.name !== 'login'" class="nav" :class="{ dark: route.name === 'quiz' }">
    <RouterLink to="/" class="logo">DUSK</RouterLink>
    <button v-if="isLogged()" class="disconnect" @click="disconnect">Déconnexion</button>
    <RouterLink v-else-if="route.name !== 'quiz'" to="/admin" class="connect">Connexion</RouterLink>
  </header>
  <RouterView />
</template>

<style scoped>
.nav { display: flex; justify-content: space-between; align-items: center; }
.connect { padding: 10px 20px; border: 0; border-radius: 10px; background: var(--ink);
  color: var(--amber); font: 700 15px var(--font-main); text-decoration: none; cursor: pointer; }
.disconnect { padding: 10px 20px; border: 0; border-radius: 10px; background: #d0342c;
  color: white; font: 700 15px var(--font-main); cursor: pointer; }
.nav.dark { animation: nav-dim 2.2s ease-in-out both; border: 0}
.nav.dark .logo { animation: logo-dim 2.2s ease-in-out both; }
@keyframes nav-dim { from { background: var(--amber); } to { background: #000; } }
@keyframes logo-dim { from { color: var(--ink); } to { color: var(--amber); } }
</style>