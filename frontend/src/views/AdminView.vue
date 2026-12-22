// Page d'administration du quiz. 
// Gère la connexion, la déconnexion, l'affichage de la liste des questions, 
// l'affichage d'une question et l'édition d'une question
// Reçoit les questions depuis l'API et émet les actions vers l'API
<script setup>
import { ref, onMounted } from 'vue'
import { isLogged, login, logout, getAllQuestions, saveQuestion, deleteQuestion } from '../api'
import QuestionsList from '../components/QuestionsList.vue'
import QuestionAdminDisplay from '../components/QuestionAdminDisplay.vue'
import QuestionEdition from '../components/QuestionEdition.vue'

const logged = ref(isLogged())
const password = ref('')
const error = ref('')
const mode = ref('list') // 'list', 'display' ou 'edit'
const questions = ref([])
const question = ref(null) // question affichée ou modifiée, null pour une création
const showPassword = ref(false)

function show(newMode, selected = null) {
  error.value = ''
  question.value = selected
  mode.value = newMode
}

function disconnect() {
  logout()
  logged.value = false
  questions.value = []
  show('list')
}

// exécute une action, recharge la liste et l'affiche ; gère les erreurs au même endroit
async function run(action) {
  error.value = ''
  try {
    if (action) await action()
    questions.value = await getAllQuestions()
    show('list')
  } catch (e) {
    if (e.message === '401') {
      disconnect()
      error.value = 'Session expirée, reconnecte-toi.'
    } else if (e.message === '400') {
      error.value = 'Question refusée : vérifie la position et les réponses.'
    } else {
      error.value = 'Le serveur ne répond pas.'
    }
  }
}

async function connect() {
  error.value = ''
  try {
    await login(password.value)
  } catch (e) {
    error.value = e.message === '401' ? 'Mauvais mot de passe' : 'Le serveur ne répond pas.'
    return
  }
  password.value = ''
  logged.value = true
  run()
}

function remove() {
  if (confirm(`Supprimer « ${question.value.title} » ?`)) {
    run(() => deleteQuestion(question.value.id))
  }
}

onMounted(() => logged.value && run())
</script>

<template>
  <main class="admin">
    <form v-if="!logged" class="login" @submit.prevent="connect">
      <h1>Administration</h1>
      <p class="welcome">Ravie de vous revoir. Veuillez saisir votre mot de passe.</p>
      <label for="password">Mot de passe <span class="req" aria-hidden="true">*</span></label>
      <div class="field">
        <input id="password" v-model="password" :type="showPassword ? 'text' : 'password'"
               required autofocus>
        <button type="button" class="eye" @click="showPassword = !showPassword"
                :aria-label="showPassword ? 'Masquer le mot de passe' : 'Afficher le mot de passe'">
          <svg v-if="!showPassword" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">
            <path fill="currentColor" d="M12 5c-5 0-9.3 3.1-11 7 1.7 3.9 6 7 11 7s9.3-3.1 11-7c-1.7-3.9-6-7-11-7zm0 11.5A4.5 4.5 0 1 1 12 7.5a4.5 4.5 0 0 1 0 9zM12 10a2 2 0 1 0 0 4 2 2 0 0 0 0-4z"/>
          </svg>
          <svg v-else viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">
            <path fill="currentColor" d="M12 5c-5 0-9.3 3.1-11 7 1.7 3.9 6 7 11 7s9.3-3.1 11-7c-1.7-3.9-6-7-11-7zm0 11.5A4.5 4.5 0 1 1 12 7.5a4.5 4.5 0 0 1 0 9zM12 10a2 2 0 1 0 0 4 2 2 0 0 0 0-4zM2.1 3 1 4.1 18.9 22 20 20.9z"/>
          </svg>
        </button>
      </div>
      <p v-if="error" class="error" role="alert">{{ error }}</p>
      <button class="main">Se connecter</button>
    </form>

    <template v-else>
      <div class="bar">
        <div>
          <h1>Administration</h1>
          <p class="welcome">Gérez les questions du quiz ci-dessous.</p>
        </div>
        <button v-if="mode === 'list'" class="add" @click="show('edit')" aria-label="Créer une question">
          <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">
            <path fill="currentColor" d="M11 5h2v6h6v2h-6v6h-2v-6H5v-2h6z"/>
          </svg>
        </button>
      </div>
      <p v-if="error" class="error" role="alert">{{ error }}</p>

      <QuestionsList v-if="mode === 'list'" :questions="questions"
                     @create="show('edit')" @select="(q) => show('display', q)" />
      <QuestionAdminDisplay v-else-if="mode === 'display'" :question="question"
                            @back="show('list')" @edit="show('edit', question)" @remove="remove" />
      <QuestionEdition v-else :question="question" :size="questions.length"
                       @cancel="show('list')" @save="(q) => run(() => saveQuestion(q))" />
    </template>
  </main>
</template>

<style>
.admin { width: min(720px, 100%); margin: 0 auto; padding: 24px 20px 60px; }
.admin h1 { margin: 0; font: 400 36px var(--font-logo); }
.admin h2 { margin: 16px 0 8px; font: 700 22px var(--font-main); }
.admin .bar { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
  gap: 12px; margin-bottom: 24px; }
.admin .actions { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 24px; }
.admin .login { width: min(360px, 100%); margin: 10vh auto 0; }
.admin .error { min-height: 20px; font-weight: 700; }
.admin .login .error { margin: 8px 0 10px; }
.admin label { display: block; margin: 16px 0 6px; font-weight: 700; }
.admin input:not([type=radio]), .admin textarea { width: 100%; padding: 10px 12px;
  border: 2px solid transparent; border-radius: 8px; background: var(--paper); font: 16px var(--font-text); }
.admin input:focus, .admin textarea:focus { outline: none; border-color: var(--ink); }
.admin button { padding: 10px 20px; border: 2px solid var(--ink); border-radius: 10px;
  background: none; color: var(--ink); font: 700 16px var(--font-main); cursor: pointer; }
.admin button.main { margin-top: 16px; background: var(--ink); color: var(--amber); }
.admin .picture { display: block; max-width: 240px; max-height: 240px; margin: 12px 0; border-radius: 10px; }

.admin .welcome { margin: 6px 0 0; color: var(--ink); }
.admin .req { color: #d0342c; font-weight: 700; }
.admin .field { position: relative; }
.admin .field input { padding-right: 44px; }
.admin .eye {
  position: absolute; right: 6px; top: 50%; transform: translateY(-50%);
  border: 0; background: none; padding: 6px; cursor: pointer;
  color: var(--ink); display: flex; align-items: center; line-height: 1;
}
.admin .add { width: 42px; height: 42px; padding: 0; display: flex;
  align-items: center; justify-content: center;
  background: var(--ink); color: var(--amber); border: 0; }
</style>