// Fichier de configuration du router Vue.js
// Définit les routes de l'application et les composants associés
// Dans le sens à telle route affiche et correspond à tel composant
import { createRouter, createWebHashHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import StartView from '../views/StartView.vue'
import QuizView from '../views/QuizView.vue'
import AdminView from '../views/AdminView.vue'

export default createRouter({
  history: createWebHashHistory(),
  routes: [
    { path: '/', name: 'home', component: HomeView },
    { path: '/start', name: 'start', component: StartView },
    { path: '/quiz', name: 'quiz', component: QuizView },
    { path: '/admin', name: 'admin', component: AdminView },
  ],
})