// Page d'accueil du quiz
// Affiche le titre, la description, le call to action
// Affiche un aperçu de la question pour donner envie de jouer
// et un classement des meilleurs scores
<script setup>
import BestScores from '../components/BestScores.vue'
import FilmStrip from '../components/FilmStrip.vue'
import QuestionCard from '../components/QuestionCard.vue'

const preview = {
  counter: '3/10',
  title: 'De quel film vient cette réplique culte ?',
  quote: '« Tu étais l’élu, c’était toi ! »',
  answers: ['Matrix', 'Retour vers le futur', 'Dune 2', 'Star Wars : La Revanche des Sith'],
  selected: 3,
}
</script>

<template>
  <main class="home">
    <FilmStrip />

    <section class="stage" aria-hidden="true">
      <div class="poster"></div>
      <div class="q"><QuestionCard v-bind="preview" /></div>
    </section>

    <section class="txt">
      <h1 class="title">DUSK</h1>
      <p class="tagline">Connais-tu vraiment tes classiques ?</p>
      <p class="desc">10 questions, 4 réponses, une seule bonne. Tente ta chance et vois si tu entres dans le classement des meilleurs cinéphiles.</p>
      <RouterLink to="/start" class="cta">Participer</RouterLink>
    </section>
    <BestScores class="scores" />
  </main>
</template>

<style scoped>
.home { position: relative; min-height: calc(100vh - 70px); display: grid;
  grid-template-columns: 1.05fr 1fr; align-items: center; gap: 24px;
  padding: 24px clamp(20px, 5vw, 64px) 0; overflow: hidden; }
.stage { position: relative; z-index: 1; height: 520px; }
.stage:hover .poster {
  transform: rotate(4deg) translateY(-10px) scale(1.03);
}
.stage:hover .q {
  transform: rotate(-3deg);
}
.poster { position: absolute; left: 22%; top: 0; width: 300px; height: 450px; border-radius: 26px;
  background: #0c0c12 url('/images/affiche.jpg') center / cover; transform: rotate(9deg);
  animation: in .7s .1s both cubic-bezier(.2,.8,.2,1); transform: rotate(9deg);
  transition: transform .3s; }
.poster:hover {
  transform: rotate(4deg) translateY(-10px) scale(1.03);
}
.q { position: absolute; left: 0; bottom: 0; width: min(320px, 86%); transform: rotate(-6deg);
  transition: transform .25s; animation: in .7s .3s both cubic-bezier(.2,.8,.2,1); }
@keyframes in { from { opacity: 0; translate: 0 40px; } }
.txt { position: relative; z-index: 1; }
.title { font-family: var(--font-logo); font-size: clamp(72px, 11vw, 128px); margin: 0; line-height: .9; }
.tagline { font-family: var(--font-main); font-weight: 700; font-size: 20px; margin: 14px 0; }
.desc { line-height: 1.6; max-width: 46ch; margin: 0 0 26px; }
.cta { font-family: var(--font-main); font-weight: 700; font-size: 18px; letter-spacing: .14em;
  text-transform: uppercase; background: var(--ink); color: var(--amber); border: 0;
  border-radius: 14px; padding: 18px 34px; cursor: pointer; transition: transform .15s; display: inline-block; text-decoration: none; }
.cta:hover { transform: translateY(-3px); }
.scores { grid-column: 1 / -1; margin-top: 72px; }
@media (max-width: 780px) { .home { grid-template-columns: minmax(0, 1fr); } .scores { order: 1; } .stage { order: 2; } }
@media (prefers-reduced-motion: reduce) { .poster, .q { animation: none; } }
</style>