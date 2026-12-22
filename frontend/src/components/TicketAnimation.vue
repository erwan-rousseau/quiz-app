// Animation du ticket de cinema
<script setup>
import { onMounted, onUnmounted } from 'vue'

defineProps({ name: String })
const emit = defineEmits(['done'])

const date = new Date().toLocaleString('fr-FR', { dateStyle: 'short', timeStyle: 'short' })
const seat = 'ABCDEF'[Math.floor(Math.random() * 6)] + (1 + Math.floor(Math.random() * 8))
const rows = [
  ['Séance', 'Quiz'],
  ['Salle', 'V.I.P'],
  ['Date', date],
  ['Place', seat],
  ['Durée', '10 questions'],
]

let timer
onMounted(() => { timer = setTimeout(() => emit('done'), 4200) })
onUnmounted(() => clearTimeout(timer))
</script>

<template>
  <div class="overlay" role="status">
    <div class="ticket">
      <div class="main">
        <p class="logo">DUSK</p>
        <p class="sub">CINÉMA - TICKET</p>
        <dl>
          <div v-for="[label, value] in rows" :key="label">
            <dt>{{ label }}</dt>
            <dd>{{ value }}</dd>
          </div>
        </dl>
        <span class="stamp">VALIDÉ</span>
      </div>
      <div class="stub">
        <p class="name">{{ name }}</p>
        <div class="barcode"></div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.overlay { position: fixed; inset: 0; z-index: 10; display: grid; place-items: center;
  background: var(--amber); overflow: hidden; }
.ticket { width: 280px; font-family: var(--font-main); text-align: center; rotate: -12deg;
  animation: in .9s cubic-bezier(.2,.8,.2,1) both, out .6s 3.5s ease-in forwards; }
p { margin: 0; }
.main, .stub { background: #fff3df; padding: 22px 24px; }
.main { position: relative; border-radius: 18px 18px 0 0; border-bottom: 2px dotted #f6cf96;
  mask: radial-gradient(circle at 0 100%, #0000 11px, #000 12px) left / 51% 100% no-repeat,
        radial-gradient(circle at 100% 100%, #0000 11px, #000 12px) right / 51% 100% no-repeat;
  animation: tear-top .8s 2.3s ease-out forwards; }
.stub { border-radius: 0 0 18px 18px;
  mask: radial-gradient(circle at 0 0, #0000 11px, #000 12px) left / 51% 100% no-repeat,
        radial-gradient(circle at 100% 0, #0000 11px, #000 12px) right / 51% 100% no-repeat;
  animation: tear-bottom .8s 2.3s cubic-bezier(.3,1.4,.5,1) forwards; }
.logo { font-family: var(--font-logo); font-size: 52px; line-height: 1; }
.sub { font-size: 12px; letter-spacing: .12em; margin-bottom: 18px; }
dl { margin: 0; font-size: 13px; }
dl div { display: flex; justify-content: space-between; padding: 6px 0;
  border-bottom: 1px solid #f6cf96; }
dd { margin: 0; font-weight: 700; }
.name { font-weight: 700; font-size: 20px; margin-bottom: 10px; overflow-wrap: anywhere; }
.barcode { height: 46px; background: repeating-linear-gradient(90deg,
  #111 0 4px, transparent 4px 6px, #111 6px 7px, transparent 7px 11px,
  #111 11px 13px, transparent 13px 15px); }
.stamp { position: absolute; right: 18px; top: 72px; padding: 4px 10px; rotate: -8deg;
  border: 3px solid #1f7a3d; border-radius: 6px; color: #1f7a3d; font-weight: 700;
  animation: stamp .35s 1.5s both; }
@keyframes in { from { translate: 0 100vh; } }
@keyframes out { to { translate: 0 -130vh; } }
@keyframes stamp { from { opacity: 0; scale: 2.5; } }
@keyframes tear-top { to { translate: 0 -10px; rotate: -2deg; } }
@keyframes tear-bottom { to { translate: 14px 34px; rotate: 7deg; } }
@media (prefers-reduced-motion: reduce) {
  .ticket, .main, .stub, .stamp { animation: none; }
}
</style>