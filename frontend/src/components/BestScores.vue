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
    <h2>Meilleurs scores</h2>
    <p v-if="message">{{ message }}</p>
    <ol v-else>
      <li v-for="(s, i) in scores" :key="i">
        <span class="name">{{ rankOf(s.score) }}. {{ s.playerName }}</span>
        <span>{{ s.score }}/{{ size }}</span>
      </li>
    </ol>
  </section>
</template>

<style scoped>
.best { position: relative; z-index: 1; width: min(560px, 100%); margin: 24px auto; }
h2 { margin: 0 0 12px; font: 400 34px var(--font-logo); text-align: center; }
p { text-align: center; }
ol { list-style: none; margin: 0; padding: 8px 22px; border-radius: 26px; background: var(--paper);
  font: 700 16px var(--font-main); }
li { display: flex; justify-content: space-between; gap: 16px; padding: 12px 0; }
li + li { border-top: 1px solid #e3e3e3; }
.name { overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }
</style>
