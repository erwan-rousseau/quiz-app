// Affichage type de la carte, donc de la question côté quiz
// numéro, intitulé, citation, 4 réponses
<script setup>
defineProps({ counter: String, title: String, quote: String, answers: Array, selected: Number })
</script>

<template>
  <article class="card" aria-hidden="true">
    <div class="top"><span class="mark">“</span><span>{{ counter }}</span></div>
    <p class="title">{{ title }}</p>
    <p class="quote">{{ quote }}</p>
    <p v-for="(a, i) in answers" :key="i" class="ans" :class="{ on: i === selected }">
      {{ 'ABCD'[i] }}. {{ a }}
    </p>
    <div class="bar"><i></i></div>
  </article>
</template>

<style scoped>
.card { background: var(--paper); border-radius: 26px; padding: 20px 22px;
  font-family: var(--font-main); box-shadow: 10px 10px 0 rgba(255,255,255,.45); }
.top { display: flex; justify-content: space-between; font-size: 12px; }
.mark { font: 54px/1 var(--font-logo); color: var(--amber); margin-top: -4px; }
.title { margin: 2px 0 4px; font-weight: 700; font-size: 14px; }
.quote { margin: 0 0 12px; font-weight: 700; font-size: 14px; color: #c9791a; }
.ans { margin: 0; padding: 5px 0; font-size: 13px; color: #8a8a8a; }
.ans.on { color: var(--ink); font-weight: 700; }
.bar { height: 5px; background: #e3e3e3; border-radius: 3px; margin-top: 12px; }
.bar i { display: block; width: 30%; height: 100%; background: var(--ink); border-radius: 3px; }
</style>