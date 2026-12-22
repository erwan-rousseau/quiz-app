import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import StartView from '../views/StartView.vue'
import QuizView from '../views/QuizView.vue'

export default createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', name: 'home', component: HomeView },
    { path: '/start', name: 'start', component: StartView },
    { path: '/quiz', name: 'quiz', component: QuizView },
  ],
})