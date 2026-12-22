// Fiche de lecture d'une question côté admin : intitulé, image, 4 réponses
//     (la bonne en gras), commentaire. Reçoit la question en prop et émet
//     'edit', 'remove' ou 'back' vers le parent qui gère les actions.
<script setup>
defineProps({ question: Object })
defineEmits(['back', 'edit', 'remove'])
</script>

<template>
  <article>
    <p>Question {{ question.position }}</p>
    <h2>{{ question.title }}</h2>
    <p>{{ question.text }}</p>
    <img v-if="question.image" :src="question.image" alt="" class="picture">
    <ul>
      <li v-for="(a, i) in question.possibleAnswers" :key="i" :class="{ good: a.isCorrect }">
        {{ 'ABCD'[i] }}. {{ a.text }} <span v-if="a.isCorrect">✓ bonne réponse</span>
      </li>
    </ul>
    <p v-if="question.comment" class="comment"><strong>Commentaire :</strong> {{ question.comment }}</p>
    <div class="actions">
      <button class="main" @click="$emit('edit')">Éditer</button>
      <button @click="$emit('remove')">Supprimer</button>
      <button @click="$emit('back')">Retour à la liste</button>
    </div>
  </article>
</template>

<style scoped>
ul { list-style: none; margin: 16px 0 0; padding: 0; }
li { padding: 8px 0; }
.good { font-weight: 700; }
.comment { white-space: pre-line; }
</style>
