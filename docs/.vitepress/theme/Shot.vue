<script setup lang="ts">
// A picture with its caption. A click shows it as large as the window allows.
import { ref } from 'vue'
import { withBase } from 'vitepress'
defineProps<{ src: string; alt: string }>()
const big = ref<HTMLDialogElement>()
</script>

<template>
  <figure class="shot">
    <button type="button" :aria-label="'Enlarge: ' + alt" @click="big?.showModal()"><img :src="withBase(src)" :alt="alt" loading="lazy"></button>
    <figcaption><slot /></figcaption>
    <dialog ref="big" @click="big?.close()"><img :src="withBase(src)" :alt="alt" loading="lazy"></dialog>
  </figure>
</template>

<style>
.shot { margin: 20px 0; }
.shot button { display: block; width: fit-content; max-width: 100%; margin: 0 auto; padding: 0; border: 1px solid var(--vp-c-divider); border-radius: 8px; overflow: hidden; cursor: zoom-in; }
.shot button:focus-visible { outline: 2px solid var(--vp-c-brand-1); outline-offset: 2px; }
.shot button img { display: block; max-height: 520px; }
.shot figcaption { margin-top: 8px; text-align: center; font-size: 13px; line-height: 20px; color: var(--vp-c-text-2); }
.shot dialog { max-width: none; max-height: none; margin: auto; padding: 0; border: 0; border-radius: 6px; background: none; cursor: zoom-out; }
.shot dialog::backdrop { background: rgba(0, 0, 0, .85); }
.shot dialog img { display: block; max-width: 97vw; max-height: 95vh; }
</style>
