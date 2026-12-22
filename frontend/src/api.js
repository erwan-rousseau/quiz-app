// Sans VITE_API_URL, on utilise les questions de test ci-dessous
import { ref } from 'vue'

const API = import.meta.env.VITE_API_URL

const q = (position, title, text, answers, good) => ({
  position, title, text, image: '/images/affiche.jpg',
  possibleAnswers: answers.map((a, i) => ({ text: a, isCorrect: i === good })),
})

const fake = [
  q(1, 'De quel film vient cette réplique culte ?', '« Tu étais l’élu, c’était toi ! »',
    ['Matrix', 'Retour vers le futur', 'Dune 2', 'Star Wars : La Revanche des Sith'], 3),
  q(2, 'Qui a réalisé ce film ?', 'Pulp Fiction',
    ['Scorsese', 'Tarantino', 'Spielberg', 'Nolan'], 1),
  q(3, 'Qui joue Jack dans ce film ?', 'Titanic',
    ['Brad Pitt', 'Johnny Depp', 'Tom Cruise', 'Leonardo DiCaprio'], 3),
]

async function call(path, options) {
  const res = await fetch(API + path, options)
  if (!res.ok) throw new Error(res.status)
  return res.json()
}

export async function getSize() {
  return API ? (await call('/quiz-info')).size : fake.length
}

export async function getQuestion(position) {
  return API ? call(`/questions?position=${position}`) : fake[position - 1]
}

// answers : numéro (1 à 4) de la réponse choisie pour chaque question
export async function sendAnswers(playerName, answers) {
  if (!API) {
    const score = answers.filter((a, i) => fake[i].possibleAnswers[a - 1].isCorrect).length
    return { playerName, score }
  }
  return call('/participations', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ playerName, answers }),
  })
}

// classement, du meilleur score au moins bon
export async function getScores(playerName, score) {
  if (API) return (await call('/quiz-info')).scores
  const others = [['Alex', 3], ['Sam', 2], ['Lina', 1], ['Noé', 1], ['Maya', 0]]
    .map(([name, points]) => ({ playerName: name, score: points }))
  const all = playerName ? [...others, { playerName, score }] : others
  return all.sort((a, b) => b.score - a.score)
}

// ---------- Administration ----------

const TOKEN = 'dusk-admin-token'

// état réactif partagé : le header réagit dès la connexion/déconnexion
export const logged = ref(Boolean(localStorage.getItem(TOKEN)))

export const isLogged = () => logged.value

export const logout = () => {
  localStorage.removeItem(TOKEN)
  logged.value = false
}

export async function login(password) {
  const { token } = await call('/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ password }),
  })
  localStorage.setItem(TOKEN, token)
  logged.value = true
}

// requête protégée : on joint le token reçu à la connexion
async function adminCall(path, method, body) {
  const res = await fetch(API + path, {
    method,
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${localStorage.getItem(TOKEN)}`,
    },
    body: body && JSON.stringify(body),
  })
  if (!res.ok) throw new Error(res.status)
}

export async function getAllQuestions() {
  const size = await getSize()
  return Promise.all(Array.from({ length: size }, (_, i) => getQuestion(i + 1)))
}

// recopie les questions dans questions.json, le fichier partagé avec Git ;
// la question est déjà enregistrée, donc un échec ici ne bloque pas l'admin
const exportQuestions = () => adminCall('/questions/export', 'POST')
  .catch((e) => console.warn('questions.json non mis à jour', e))

// une question qui a déjà un id est modifiée, sinon elle est créée
export async function saveQuestion(question) {
  if (question.id) await adminCall(`/questions/${question.id}`, 'PUT', question)
  else await adminCall('/questions', 'POST', question)
  await exportQuestions()
}

export async function deleteQuestion(id) {
  await adminCall(`/questions/${id}`, 'DELETE')
  await exportQuestions()
}