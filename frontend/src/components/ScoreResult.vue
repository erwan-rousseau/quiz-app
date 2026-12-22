// Page de résultat après le quiz. 
// Affiche le score du joueur et son rang dans le classement avec l'étoile
<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { getScores } from '../api'

const props = defineProps({ name: String, score: Number, size: Number })

const root = ref(null)
const scores = ref([])
const error = ref(false)
const scale = ref(1)

// deux scores égaux ont le même rang
const rankOf = (points) => scores.value.filter((s) => s.score > points).length + 1
const rank = computed(() => rankOf(props.score))
const isMe = (s) => s.playerName === props.name && s.score === props.score

// les 5 meilleurs, plus le joueur s'il n'en fait pas partie
const rows = computed(() => {
  const top = scores.value.slice(0, 5)
  const me = scores.value.find(isMe)
  return me && !top.some(isMe) ? [...top, me] : top
})

// l'étoile rétrécit avec le défilement, jusqu'à la moitié de sa taille
function onScroll() {
  const scrolled = Math.max(0, -root.value.getBoundingClientRect().top)
  scale.value = Math.max(0.5, 1 - scrolled / window.innerHeight)
}

onMounted(async () => {
  window.scrollTo(0, 0)
  window.addEventListener('scroll', onScroll, { passive: true })
  try {
    scores.value = await getScores(props.name, props.score)
  } catch {
    error.value = true
  }
})
onUnmounted(() => window.removeEventListener('scroll', onScroll))
</script>

<template>
  <div ref="root" class="result">
    <section class="hero" :style="{ transform: `scale(${scale})` }">
      <div class="beam" aria-hidden="true"></div>
      <h1>SCORE</h1>
      <div class="star">
        <svg viewBox="-6 -6 212 200" aria-hidden="true">
          <polygon points="100,6 122,72 194,72 136,114 158,182 100,141 42,182 64,114 6,72 78,72" />
        </svg>
        <div class="inside">
          <strong>{{ score }}/{{ size }}</strong>
          <span>{{ name }}</span>
          <svg class="camera" viewBox="0 0 40 40" aria-hidden="true">
            <circle cx="20" cy="20" r="19" fill="#2b1a05" stroke="#ffe2a8" stroke-width="1.5" />
            <g fill="#f9ab41">
              <circle cx="16" cy="14" r="5" /><circle cx="25" cy="15" r="4" />
              <rect x="10" y="19" width="18" height="10" rx="2" />
              <path d="M28 22l6-3v10l-6-3z" />
            </g>
          </svg>
        </div>
      </div>
      <p v-if="scores.length">Tu es {{ rank === 1 ? '1er' : rank + 'e' }} sur {{ scores.length }} cinéphiles</p>
      <p class="hint">Fais défiler pour voir le classement ↓</p>
    </section>

    <section class="ranking">
      <h2>Classement</h2>
      <p v-if="error">Le classement est indisponible.</p>
      <ol v-else>
        <li v-for="(s, i) in rows" :key="i" :class="{ me: isMe(s) }">
          <span>{{ rankOf(s.score) }}. {{ s.playerName }}</span><span>{{ s.score }}/{{ size }}</span>
        </li>
      </ol>
      <RouterLink to="/" class="back">Retour à l’accueil</RouterLink>
    </section>
  </div>
</template>

<style scoped>
.result { width: 100%; text-align: center; }
.hero { position: sticky; top: 0; height: 100vh; display: flex; flex-direction: column;
  align-items: center; justify-content: center; gap: 16px; transform-origin: top center; }
.beam { position: absolute; inset: 0 0 20%; margin: auto; width: min(640px, 100%);
  background: linear-gradient(rgba(249,171,65,.28), transparent);
  clip-path: polygon(30% 0, 70% 0, 100% 100%, 0 100%); }
h1 { position: relative; margin: 0; font: 400 64px var(--font-logo); color: var(--amber); }
.star { position: relative; width: min(340px, 85vw); animation: drop 1.1s cubic-bezier(.3,1.4,.5,1) both; }
.star > svg { display: block; width: 100%; }
.camera { width: 34px; margin-top: 6px; }
polygon { fill: #e24444; stroke: var(--amber); stroke-width: 7; }
.inside { position: absolute; inset: 40% 0 auto; display: flex; flex-direction: column; align-items: center; }
strong { font: 400 44px var(--font-logo); color: #fff; animation: pop .5s 1s both; }
.inside span { max-width: 40%; overflow: hidden; white-space: nowrap; text-overflow: ellipsis;
  font: 16px var(--font-logo); text-transform: uppercase; color: #ffe2a8; }
p { position: relative; margin: 0; font-weight: 700; }
.hint { font-weight: 400; font-size: 13px; color: #9a9a9a; }
.ranking { position: relative; min-height: 50vh; width: min(460px, 90%); margin: 0 auto; }
h2 { margin-top: 0; font: 400 34px var(--font-logo); color: var(--amber); }
ol { list-style: none; margin: 0 0 24px; padding: 0; }
li { display: flex; justify-content: space-between; padding: 10px 14px; border-bottom: 1px solid #333; }
li.me { border: 2px solid var(--amber); border-radius: 10px; color: var(--amber); font-weight: 700; }
.back { display: inline-block; padding: 12px 24px; margin-bottom: 30px; border-radius: 10px;
  background: var(--amber); color: #000; font-weight: 700; text-decoration: none; }
@keyframes drop { from { opacity: 0; scale: 3; rotate: -120deg; } }
@keyframes pop { from { opacity: 0; scale: 2; } }
@media (prefers-reduced-motion: reduce) { .star, strong { animation: none; } }
</style>