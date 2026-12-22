// Turns a ```bp block into a drawn Blueprint graph. One line per node, then the links.
//
//   Class.Function                         a node of the plugin, its pins read from the headers
//   name = Class.Function @2,1 Pin=value   named, in column 2 and row 1, with a value typed on a pin
//   name = event Title -> Pin:type         an engine node, by hand: event, call, pure or get
//   name = call Title (Pin:type=value) -> Pin:type
//   a > b > c                              white wire
//   a.Pin > b.Pin                          data wire, or white wire from a named exec pin. Pin#2: the second pin of that name
//
// A graph of several nodes folds the advanced pins it does not use, as the editor does, and must link every Target.
import { readFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'

interface Pin { n: string; k: string; c: string; v?: string; on?: boolean; a?: number }
interface Node { id: string; title: string; sub: string; kind: string; in: Pin[]; out: Pin[]; more?: boolean; col: number; row: number }

const FILE = fileURLToPath(new URL('./nodes.json', import.meta.url))
const COLOR: Record<string, string> = { boolean: 'bool', integer: 'int' }

function pins(text = ''): Pin[] {
  return text.split(',').map(s => s.trim()).filter(Boolean).map(s => {
    const m = /^(.*?):(\w+)(\[\])?(?:=(.*))?$/.exec(s)
    if (!m) throw new Error(`bp: bad pin "${s}"`)
    return { n: m[1], k: COLOR[m[2]] ?? m[2], c: m[3] ? 'array' : '', ...(m[4] !== undefined ? { v: m[4] } : {}) }
  })
}

export function graph(src: string) {
  const known = JSON.parse(readFileSync(FILE, 'utf-8'))
  const nodes: Node[] = [], wires: { a: string; b: string; k: string }[] = []
  const get = (id: string) => { const n = nodes.find(n => n.id === id); if (!n) throw new Error(`bp: no node "${id}"`); return n }
  const pin = (list: Pin[], name: string, n: Node) => {
    const [, label, nth] = /^(.*?)(?:#(\d))?$/.exec(name)!
    const found = list.flatMap((p, i) => (name ? p.n === label : p.k === 'exec') ? [i] : []), i = found[nth ? +nth - 1 : 0] ?? -1
    if (i < 0) throw new Error(`bp: "${n.title}" has no pin "${name || 'exec'}"`)
    list[i].on = true
    return i
  }
  for (const raw of src.split('\n')) {
    let line = raw.trim()
    if (!line || line.startsWith('#')) continue
    if (line.includes(' > ')) {
      const ends = line.split(' > ').map(s => { const i = s.indexOf('.'); return i < 0 ? [s.trim(), ''] : [s.slice(0, i).trim(), s.slice(i + 1).trim()] })
      for (let i = 0; i + 1 < ends.length; ++i) {
        const a = get(ends[i][0]), b = get(ends[i + 1][0]), p = pin(a.out, ends[i][1], a), q = pin(b.in, ends[i + 1][1], b)
        if ((a.out[p].k === 'exec') !== (b.in[q].k === 'exec')) throw new Error(`bp: "${line}" joins an exec pin and a value`)
        wires.push({ a: `${a.id}.o${p}`, b: `${b.id}.i${q}`, k: a.out[p].k })
      }
      continue
    }
    let id = `n${nodes.length}`, col = nodes.length + 1, row = 1
    const named = /^(\w+) = (.*)$/.exec(line)
    if (named) { id = named[1]; line = named[2] }
    const at = /\s@(\d+),(\d+)/.exec(line)
    if (at) { col = +at[1]; row = +at[2]; line = line.replace(at[0], '') }
    const own = /^(event|call|pure|get)\s+(.*?)(?:\s*\((.*)\))?(?:\s*->\s*(.*))?$/.exec(line)
    let node: Node
    if (own) {
      node = { id, title: own[2], sub: '', kind: own[1], in: pins(own[3]), out: pins(own[4]), col, row }
      const exec = (): Pin => ({ n: '', k: 'exec', c: '' })
      if (own[1] === 'call') node.in.unshift(exec())
      if ((own[1] === 'call' || own[1] === 'event') && !node.out.some(p => p.k === 'exec')) node.out.unshift(exec())
    } else {
      const m = /^(\w+\.\w+)\s*(.*)$/.exec(line)
      if (!m || !known[m[1]]) throw new Error(`bp: unknown node "${line}"`)
      node = { ...structuredClone(known[m[1]]), id, col, row }
      for (const s of m[2].split(';').map(s => s.trim()).filter(Boolean)) {
        const i = s.indexOf('='), p = node.in.find(p => p.n === s.slice(0, i).trim())
        if (!p) throw new Error(`bp: "${node.title}" has no input "${s}"`)
        p.v = s.slice(i + 1).trim(); delete p.a
      }
    }
    nodes.push(node)
  }
  if (nodes.length > 1) for (const n of nodes) {
    if (n.in[1]?.n === 'Target' && !n.in[1].on && !n.in[1].v) throw new Error(`bp: the Target of "${n.title}" is not linked`)
    const kept = n.in.map((p, i) => ({ p, i })).filter(({ p }) => !p.a || p.on)
    if (kept.length === n.in.length) continue
    for (const w of wires) if (w.b.startsWith(`${n.id}.i`)) w.b = `${n.id}.i${kept.findIndex(k => k.i === +w.b.slice(n.id.length + 2))}`
    n.in = kept.map(k => k.p); n.more = true
  }
  return { nodes, wires }
}

export function bpPlugin(md: any) {
  const fence = md.renderer.rules.fence
  md.renderer.rules.fence = (tokens: any, i: number, ...rest: any[]) =>
    tokens[i].info.trim() === 'bp' ? `<BpGraph g="${encodeURIComponent(JSON.stringify(graph(tokens[i].content)))}" />\n` : fence(tokens, i, ...rest)
}
