<script setup>
defineProps({ questions: Array })
defineEmits(['create', 'select'])
</script>

<template>
  <button class="main" @click="$emit('create')">Créer une question</button>
  <p v-if="!questions.length">Aucune question pour le moment.</p>
  <ol>
    <li v-for="q in questions" :key="q.id">
      <button class="item" @click="$emit('select', q)">{{ q.position }}. {{ q.title }}</button>
    </li>
  </ol>
</template>

<style scoped>
ol { list-style: none; margin: 24px 0 0; padding: 0; }
li { margin-bottom: 10px; }
.item { width: 100%; border-color: transparent; background: var(--paper); text-align: left; }
.item:hover, .item:focus-visible { border-color: var(--ink); }
</style>
