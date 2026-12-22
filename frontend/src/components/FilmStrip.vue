// Animation en charge de la bande jaune qui défile derrière la page d'accueil.
<template>
  <div class="band" aria-hidden="true"><div class="strip"></div></div>
</template>

<style scoped>
.band { position: absolute; left: -12%; top: 4%; width: 124%; height: 120px;
  transform: rotate(-9deg); overflow: hidden; z-index: 0; pointer-events: none; }
.strip { position: absolute; top: 0; left: -840px; width: calc(100% + 1680px); height: 120px;
  background:
    linear-gradient(90deg, var(--amber) 14px, transparent 14px) 7px 10px / 28px 11px repeat-x,
    linear-gradient(90deg, var(--amber) 14px, transparent 14px) 7px calc(100% - 10px) / 28px 11px repeat-x,
    linear-gradient(90deg, rgba(255,255,255,.14) 92px, transparent 92px) 14px 28px / 120px 64px repeat-x,
    rgba(17,17,17,.6);
  animation: roll 36s linear infinite; }
@keyframes roll { to { transform: translateX(840px); } }
@media (prefers-reduced-motion: reduce) { .strip { animation: none; } }
</style>