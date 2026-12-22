// Page du quiz
// Reçoit les questions depuis l'API et envoie les réponses à l'API pour récupérer le score final
<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { getSize, getQuestion, sendAnswers } from '../api'
import ScoreResult from '../components/ScoreResult.vue'

const router = useRouter()
const playerName = sessionStorage.getItem('playerName')
const size = ref(0)
const question = ref(null)
const result = ref(null)
const error = ref('')
const busy = ref(false)
const chosen = ref(0) // numéro de la réponse choisie, 0 tant que le joueur n'a pas répondu
const answers = []

async function load() {
  busy.value = true
  error.value = ''
  try {
    if (!size.value) size.value = await getSize()
    if (!size.value) {
      error.value = 'Aucune question pour le moment.'
    } else if (answers.length < size.value) {
      question.value = await getQuestion(answers.length + 1)
      chosen.value = 0
    } else {
      result.value = await sendAnswers(playerName, answers)
    }
  } catch {
    error.value = 'Le serveur ne répond pas.'
  }
  busy.value = false
}

function choose(number) {
  if (busy.value || chosen.value) return
  answers.push(number)
  chosen.value = number
  // avec un commentaire, on attend que le joueur clique sur « Suivant »
  if (!question.value.comment) load()
}

// après la réponse, on montre la bonne et, si le joueur s'est trompé, son choix
function stateOf(answer, number) {
  if (!chosen.value || !question.value.comment) return ''
  if (answer.isCorrect) return 'good'
  return number === chosen.value ? 'bad' : ''
}

onMounted(() => (playerName ? load() : router.replace('/start')))
</script>
<template>
<main class="quiz" :class="{ done: result }">
  <ScoreResult v-if="result" :name="result.playerName" :score="result.score" :size="size" />

  <section v-else class="content">
      <div v-if="error" role="alert">
        <h1>{{ error }}</h1>
        <button class="answer" @click="load">Réessayer</button>
      </div>

      <article v-else-if="question">
        <img v-if="question.image" :src="question.image" alt="" class="poster">
        <p class="count">QUESTION {{ question.position }} SUR {{ size }}</p>
        <h1>{{ question.title }}</h1>
        <p class="text">{{ question.text }}</p>
        <button v-for="(a, i) in question.possibleAnswers" :key="`${question.position}-${i}`"
                class="answer" :class="stateOf(a, i + 1)" :disabled="busy || chosen > 0" @click="choose(i + 1)">
          {{ 'ABCD'[i] }}. {{ a.text }}
        </button>
        <div v-if="chosen && question.comment" class="comment" role="status">
          <strong>{{ question.possibleAnswers[chosen - 1].isCorrect ? 'Bonne réponse !' : 'Raté !' }}</strong>
          <p>{{ question.comment }}</p>
          <button class="next" :disabled="busy" @click="load">
            {{ question.position < size ? 'Suivant' : 'Voir mon score' }}
          </button>
        </div>
        <progress :value="question.position" :max="size"></progress>
      </article>

      <p v-else>Chargement…</p>
    </section>
  </main>
</template>

<style scoped>
.quiz { overflow: clip; min-height: calc(100vh - 62px); display: grid; place-items: center;
  padding: 30px 20px; color: #fff; font-family: var(--font-main); background: #000;
  animation: dim 2.2s ease-in-out both; }
.quiz.done { display: block; padding: 0; }
.content { position: relative; width: min(560px, 100%); animation: show 1s 1.8s both; }
.poster { position: absolute; z-index: -1; top: -60px; right: -170px; width: 240px;
  border-radius: 22px; rotate: 9deg; opacity: .45; }
.count { margin: 0; color: var(--amber); font-size: 13px; }
h1 { margin: 8px 0; font-size: 22px; }
.text { margin: 24px 0 32px; color: var(--amber); font-weight: 700; font-size: 20px; }
.answer { display: block; width: fit-content; padding: 8px 0; border: 0; background: none;
  color: #9a9a9a; text-align: left; font: 18px var(--font-main); text-decoration: none; cursor: pointer; }
.answer:enabled:hover, .answer:focus-visible { color: #fff; }
.answer.good { color: #7ddc8c; font-weight: 700; }
.answer.good::after { content: ' ✓'; }
.answer.bad { color: #ff7a7a; }
.answer.bad::after { content: ' ✗'; }
.comment { margin-top: 24px; padding: 18px 20px; border-left: 4px solid var(--amber); background: #1a1a1a; }
.comment strong { color: var(--amber); }
.comment p { margin: 8px 0 16px; line-height: 1.5; white-space: pre-line; }
.next { padding: 10px 24px; border: 0; border-radius: 10px; background: var(--amber); color: #000;
  font: 700 16px var(--font-main); cursor: pointer; }
progress { display: block; width: 100%; height: 5px; margin-top: 48px; border: 0; border-radius: 3px;
  overflow: hidden; appearance: none; background: #ddd; }
progress::-webkit-progress-bar { background: #ddd; }
progress::-webkit-progress-value { background: var(--amber); }
progress::-moz-progress-bar { background: var(--amber); }
@media (max-width: 900px) {
  .poster { position: static; display: block; width: 130px; margin: 0 0 20px; opacity: 1; }
}
@keyframes dim { from { background-color: var(--amber); } }
@keyframes show { from { opacity: 0; } }
@media (prefers-reduced-motion: reduce) { .quiz, .content { animation: none; } }
</style>