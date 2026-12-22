// Page de démarrage du quiz
// avec entrée du prénom, animation du ticket et redirection vers le quiz
<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import FilmStrip from '../components/FilmStrip.vue'
import TicketAnimation from '../components/TicketAnimation.vue'

const router = useRouter()
const name = ref('')
const error = ref('')
const showTicket = ref(false)

function start() {
  const playerName = name.value.trim()
  if (!playerName) {
    error.value = 'Entre ton prénom pour démarrer.'
    return
  }
  sessionStorage.setItem('playerName', playerName)
  showTicket.value = true
}
</script>

<template>
  <main class="start">
    <FilmStrip />
    <TicketAnimation v-if="showTicket" :name="name.trim()" @done="router.push('/quiz')" />
    <form class="content" @submit.prevent="start">
      <h1 class="title">DUSK</h1>
      <label class="question" for="name">Qui entre en salle ?</label>
      <p class="desc">Entre ton prénom et on t’imprime ton ticket !</p>
      <input id="name" v-model="name" type="text" maxlength="30"
             autocomplete="given-name" autofocus @input="error = ''">
      <p class="error" role="alert">{{ error }}</p>
      <button class="cta" type="submit">Démarrer</button>
    </form>
  </main>
</template>

<style scoped>
.start { position: relative; min-height: calc(100vh - 70px); display: grid;
  place-items: center; padding: 24px 20px; overflow: hidden; }
.content { position: relative; z-index: 1; display: flex; flex-direction: column;
  align-items: center; text-align: center; width: min(360px, 100%); }
.title { font-family: var(--font-logo); font-size: clamp(72px, 11vw, 112px);
  font-weight: 400; margin: 0; line-height: 1; }
.question { font-family: var(--font-main); font-weight: 700; font-size: 22px; margin-top: 16px; }
.desc { margin: 8px 0 28px; font-size: 14px; }
input { width: 100%; padding: 12px 14px; border: 2px solid transparent; border-radius: 8px;
  background: var(--paper); font: 700 18px var(--font-main); text-align: center; }
input:focus { outline: none; border-color: var(--ink); }
.error { min-height: 20px; margin: 8px 0; font-weight: 700; font-size: 14px; }
.cta { font-family: var(--font-main); font-weight: 700; font-size: 18px; background: var(--ink);
  color: var(--amber); border: 0; border-radius: 10px; padding: 14px 44px; cursor: pointer;
  transition: transform .15s; }
.cta:hover { transform: translateY(-3px); }
</style>