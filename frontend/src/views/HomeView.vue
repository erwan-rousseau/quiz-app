<template>
  <main class="home">
    <h1 class="title">DUSK</h1>
    <p class="tagline">Connais-tu vraiment tes classiques ?</p>
    <p class="desc">
      10 questions, 4 réponses, une seule bonne. Tente ta chance et vois si
      tu entres dans le classement des meilleurs cinéphiles.
    </p>
    <button class="cta" type="button">Participer</button>
  </main>
</template>

<style scoped>
.home { padding: 40px clamp(20px, 5vw, 64px); max-width: 640px; }
.title { font-family: var(--font-logo); font-size: clamp(72px, 12vw, 128px); margin: 0; line-height: .9; }
.tagline { font-family: var(--font-main); font-weight: 700; font-size: 20px; margin: 14px 0; }
.desc { line-height: 1.6; max-width: 46ch; margin: 0 0 26px; }
.cta {
  font-family: var(--font-main); font-weight: 700; font-size: 18px;
  letter-spacing: .14em; text-transform: uppercase;
  background: var(--ink); color: var(--amber);
  border: 0; border-radius: 14px; padding: 18px 34px; cursor: pointer;
  transition: transform .15s;
}
.cta:hover { transform: translateY(-3px); }
</style>