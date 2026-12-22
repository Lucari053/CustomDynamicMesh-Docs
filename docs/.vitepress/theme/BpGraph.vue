<script setup lang="ts">
import { nextTick, onBeforeUnmount, onMounted, ref } from 'vue'
const props = defineProps<{ g: string }>()
const { nodes, wires } = JSON.parse(decodeURIComponent(props.g))
const root = ref<HTMLElement>(), paths = ref<{ d: string; k: string }[]>([]), size = ref([0, 0])
let watcher: ResizeObserver | undefined

// The wires follow the pins as the browser laid them out.
function draw() {
  const el = root.value
  if (!el || !wires.length) return
  const o = el.getBoundingClientRect()
  const at = (id: string) => {
    const r = el.querySelector(`[data-pin="${id}"]`)!.getBoundingClientRect()
    return [r.left + r.width / 2 - o.left, r.top + r.height / 2 - o.top]
  }
  size.value = [el.offsetWidth, el.offsetHeight]
  paths.value = wires.map((w: any) => {
    const [x, y] = at(w.a), [u, v] = at(w.b), c = Math.max(30, Math.abs(u - x) / 2)
    return { d: `M${x} ${y}C${x + c} ${y} ${u - c} ${v} ${u} ${v}`, k: w.k }
  })
}
onMounted(() => nextTick(() => { draw(); watcher = new ResizeObserver(draw); watcher.observe(root.value!); document.fonts?.ready.then(draw) }))
onBeforeUnmount(() => watcher?.disconnect())
</script>

<template>
  <div class="bp" tabindex="0" role="figure" :aria-label="'Blueprint: ' + nodes.map((n: any) => n.title).join(', ')">
    <div ref="root" class="bp-in">
      <svg :width="size[0]" :height="size[1]" aria-hidden="true"><path v-for="(p, i) in paths" :key="i" :d="p.d" :class="'k-' + p.k" /></svg>
      <div v-for="n in nodes" :key="n.id" class="bp-node" :class="'n-' + n.kind" :style="{ gridColumn: n.col, gridRow: n.row }">
        <div v-if="n.kind !== 'get'" class="bp-head"><b>{{ n.title }}</b><small v-if="n.sub">{{ n.sub }}</small></div>
        <div class="bp-body">
          <div>
            <div v-for="(p, i) in n.in" :key="i" class="bp-pin">
              <i :data-pin="n.id + '.i' + i" :class="['k-' + p.k, p.c, { on: p.on }]" /><span v-if="p.n">{{ p.n }}</span>
              <template v-if="!p.on && p.v"><em v-if="p.k === 'bool'" class="box">{{ p.v === 'true' ? '✓' : '' }}</em><em v-else>{{ p.v }}</em></template>
            </div>
          </div>
          <div class="bp-out">
            <div v-for="(p, i) in n.out" :key="i" class="bp-pin"><span v-if="p.n">{{ p.n }}</span><i :data-pin="n.id + '.o' + i" :class="['k-' + p.k, p.c, { on: p.on }]" /></div>
          </div>
        </div>
        <div v-if="n.more" class="bp-more" title="More pins">⌄</div>
      </div>
    </div>
  </div>
</template>

<style>
.bp { margin: 16px 0; overflow-x: auto; border-radius: 8px; background: #1b1b1b; background-image: linear-gradient(#262626 1px, transparent 1px), linear-gradient(90deg, #262626 1px, transparent 1px); background-size: 16px 16px; }
.bp-in { position: relative; display: grid; grid-auto-columns: max-content; justify-content: start; align-items: start; gap: 16px 34px; width: max-content; min-width: 100%; padding: 16px; }
.bp svg { position: absolute; inset: 0; pointer-events: none; }
.bp path { fill: none; stroke: currentColor; stroke-width: 2; }
.bp path.k-exec { stroke-width: 3; }
.bp-node { position: relative; min-width: 110px; border: 1px solid #000; border-radius: 7px; background: rgba(18, 19, 20, .93); color: #e6e6e6; font-size: 11.5px; line-height: 16px; box-shadow: 0 3px 8px rgba(0, 0, 0, .5); }
.bp-head { padding: 5px 12px 5px 10px; border-radius: 6px 6px 0 0; background: linear-gradient(90deg, #33617f, #1d2c36); }
.bp-head b { display: block; font-weight: 600; white-space: nowrap; }
.bp-head small { display: block; font-size: 10.5px; line-height: 13px; color: #b9c3c9; white-space: nowrap; }
.n-pure .bp-head { background: linear-gradient(90deg, #4d6f42, #232c20); }
.n-event .bp-head { background: linear-gradient(90deg, #8c1717, #351212); }
.n-get { justify-self: end; min-width: 0; border-radius: 14px; }
.bp-body { display: flex; justify-content: space-between; gap: 14px; padding: 5px 8px; }
.bp-more { height: 15px; margin-top: -6px; text-align: center; line-height: 8px; color: #9a9a9a; }
.bp-pin { display: flex; align-items: center; gap: 6px; min-height: 21px; white-space: nowrap; }
.bp-out .bp-pin { justify-content: flex-end; }
.bp-pin i { flex: none; width: 11px; height: 11px; border: 2px solid currentColor; border-radius: 50%; }
.bp-pin i.on { background: currentColor; }
.bp-pin i.k-exec { width: 12px; height: 12px; border: 0; border-radius: 0; background: currentColor; clip-path: polygon(0 0, 50% 0, 100% 50%, 50% 100%, 0 100%); opacity: .45; }
.bp-pin i.k-exec.on { opacity: 1; }
.bp-pin i.array { border: 0; border-radius: 0; background: conic-gradient(currentColor 0 0) 0 0 / 3px 3px; background: repeating-linear-gradient(90deg, currentColor 0 3px, transparent 3px 4px); -webkit-mask: repeating-linear-gradient(#000 0 3px, transparent 3px 4px); mask: repeating-linear-gradient(#000 0 3px, transparent 3px 4px); }
.bp-pin i.map, .bp-pin i.set { border-radius: 2px; border-style: double; border-width: 3px; }
.bp-pin em { padding: 0 6px; border: 1px solid #4a4a4a; border-radius: 4px; background: #0d0d0d; color: #cfcfcf; font-size: 10.5px; font-style: normal; line-height: 15px; }
.bp-pin em.box { width: 15px; height: 15px; padding: 0; text-align: center; line-height: 13px; color: #4aa8ff; }
.bp .k-exec { color: #fff } .bp .k-bool { color: #b01010 } .bp .k-byte { color: #0b8a7d } .bp .k-int { color: #1fe3af } .bp .k-float { color: #a3e34f }
.bp .k-name { color: #cc82ff } .bp .k-string { color: #ff00d4 } .bp .k-text { color: #e27aa6 } .bp .k-vector { color: #ffca23 } .bp .k-rotator { color: #a0a8ff }
.bp .k-transform { color: #ff7300 } .bp .k-object { color: #00aaf5 } .bp .k-class { color: #7a35e0 } .bp .k-struct { color: #1f78e8 } .bp .k-delegate { color: #ff3838 }
</style>
