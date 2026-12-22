// Formulaire d'édit d'une question côté admin
// Reçoit la question à éditer en prop
<script setup>
import { ref } from 'vue'

const props = defineProps({ question: Object, size: Number })
const emit = defineEmits(['save', 'cancel'])

// une nouvelle question peut se placer juste après la dernière
const maxPosition = props.question ? props.size : props.size + 1

// copie locale : on ne modifie pas la question d'origine tant qu'on n'a pas enregistré
const old = props.question
const form = ref({
  id: old?.id,
  position: old?.position ?? maxPosition,
  title: old?.title ?? '',
  text: old?.text ?? '',
  image: old?.image ?? '',
  comment: old?.comment ?? '',
})
const answers = ref([0, 1, 2, 3].map((i) => old?.possibleAnswers[i]?.text ?? ''))
const good = ref(old ? old.possibleAnswers.findIndex((a) => a.isCorrect) : 0)
const imageError = ref('')

// réduit l'image à 800 px maximum et la convertit en texte base 64
async function chooseImage(event) {
  const file = event.target.files[0]
  if (!file) return
  imageError.value = ''
  try {
    const picture = await createImageBitmap(file)
    const scale = Math.min(1, 800 / Math.max(picture.width, picture.height))
    const canvas = document.createElement('canvas')
    canvas.width = Math.round(picture.width * scale)
    canvas.height = Math.round(picture.height * scale)
    const context = canvas.getContext('2d')
    context.fillStyle = '#fff' // le JPEG ne gère pas la transparence
    context.fillRect(0, 0, canvas.width, canvas.height)
    context.drawImage(picture, 0, 0, canvas.width, canvas.height)
    form.value.image = canvas.toDataURL('image/jpeg', 0.8)
  } catch {
    imageError.value = 'Ce fichier n’est pas une image lisible.'
  }
}

function save() {
  emit('save', {
    ...form.value,
    possibleAnswers: answers.value.map((text, i) => ({ text, isCorrect: i === good.value })),
  })
}
</script>

<template>
  <form @submit.prevent="save">
    <h2>{{ question ? 'Modifier la question' : 'Nouvelle question' }}</h2>

    <label for="position">Position (1 à {{ maxPosition }})</label>
    <input id="position" v-model.number="form.position" type="number" min="1" :max="maxPosition" required>

    <label for="title">Titre</label>
    <input id="title" v-model.trim="form.title" required>

    <label for="text">Intitulé</label>
    <textarea id="text" v-model.trim="form.text" rows="3" required></textarea>

    <label for="image">Image</label>
    <input id="image" type="file" accept="image/*" @change="chooseImage">
    <p v-if="imageError" class="error" role="alert">{{ imageError }}</p>
    <img v-if="form.image" :src="form.image" alt="Aperçu de l’image" class="picture">

    <fieldset>
      <legend>Réponses (coche la bonne)</legend>
      <div v-for="(_, i) in answers" :key="i" class="line">
        <input v-model="good" type="radio" name="good" :value="i" :aria-label="`Réponse ${'ABCD'[i]} correcte`">
        <input v-model.trim="answers[i]" :aria-label="`Intitulé de la réponse ${'ABCD'[i]}`" required>
      </div>
    </fieldset>

    <label for="comment">Commentaire affiché après la réponse (facultatif)</label>
    <textarea id="comment" v-model.trim="form.comment" rows="4"></textarea>

    <div class="actions">
      <button class="main">Enregistrer</button>
      <button type="button" @click="$emit('cancel')">Annuler</button>
    </div>
  </form>
</template>

<style scoped>
fieldset { margin: 20px 0 0; padding: 0; border: 0; }
legend { padding: 0; font-weight: 700; }
.line { display: flex; align-items: center; gap: 12px; margin-top: 10px; }
.line input[type=radio] { width: 20px; height: 20px; flex: none; accent-color: var(--ink); }
</style>
