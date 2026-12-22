// Page dédiée au classement des meilleurs scores. Les scores sont récupérés depuis l'API
// Charge en parallèle le nombre total de questions (getSize) et tous les
// scores (getScores) au montage. rankOf gère les ex æquo : deux scores
// égaux ont le même rang. Affiche un message si le classement est vide
// ou indisponible.
<script setup>
import { ref, onMounted } from 'vue'
import { getSize, getScores } from '../api'

const scores = ref([])
const size = ref(0)
const message = ref('')

onMounted(async () => {
  try {
    const [total, all] = await Promise.all([getSize(), getScores()])
    size.value = total
    scores.value = all.slice(0, 5) // déjà triés du meilleur au moins bon
    if (!all.length) message.value = 'Personne au classement. Sois le premier !'
  } catch {
    message.value = 'Le classement est indisponible.'
  }
})

// deux scores égaux ont le même rang
const rankOf = (points) => scores.value.filter((s) => s.score > points).length + 1
</script>

<template>
  <section class="best">
    <h2>Classement</h2>
    <p class="intro">
      Les meilleurs cinéphiles du moment. Toi aussi, entre dans la légende.
    </p>
    <p v-if="message" class="intro">{{ message }}</p>
    <ol v-else>
      <li v-for="s in scores" :key="s.playerName">
        <span class="name">{{ rankOf(s.score) }}. {{ s.playerName }}</span>
        <span class="pts">{{ s.score }}/{{ size }}</span>
      </li>
    </ol>
  </section>
</template>

<style scoped>
.best {
  position: relative;
  z-index: 1;
  width: 100vw;
  margin-left: calc(50% - 50vw);
  padding: 36px 0;
  background: var(--ink);
  color: var(--paper);
}
h2 {
  margin: 0 0 8px;
  font: 400 34px var(--font-logo);
  text-align: center;
  color: var(--amber);
}
.intro { text-align: center; margin: 0 0 20px; color: #d8d8d8; }
ol {
  list-style: none;
  margin: 0 auto;
  padding: 0;
  max-width: 640px;
  font: 700 16px var(--font-main);
}
li { display: flex; justify-content: space-between; gap: 16px; padding: 12px 0; }
li + li { border-top: 1px solid rgba(249, 171, 65, .25); }
.name { overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }
.pts { color: var(--amber); }
</style>