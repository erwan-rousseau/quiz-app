import { createRouter, createWebHashHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import StartView from '../views/StartView.vue'
import QuizView from '../views/QuizView.vue'
import AdminView from '../views/AdminView.vue'

export default createRouter({
  // adresses en /#/admin : Nginx n'a qu'une seule page à servir, recharger ne donne pas d'erreur 404
  history: createWebHashHistory(),
  routes: [
    { path: '/', name: 'home', component: HomeView },
    { path: '/start', name: 'start', component: StartView },
    { path: '/quiz', name: 'quiz', component: QuizView },
    { path: '/admin', name: 'admin', component: AdminView },
  ],
})