import { defineConfig } from 'vitepress'
import { bpPlugin } from './bp'

// The site's folder on its host: '/' for a domain of its own, '/<repository>/' for GitHub Pages.
const base = process.env.DOCS_BASE || '/'

export default defineConfig({
  base,
  lang: 'en-US',
  title: 'Custom Dynamic Mesh',
  description: 'Documentation of Custom Dynamic Mesh, a plugin for Unreal Engine that edits and cuts meshes at runtime.',
  head: [['link', { rel: 'icon', href: `${base}icon.png` }]],
  cleanUrls: true,
  lastUpdated: false,
  markdown: { config: md => { bpPlugin(md) } },
  themeConfig: {
    logo: '/icon.png',
    search: { provider: 'local' },
    outline: [2, 3],
    nav: [
      { text: 'Guide', link: '/guide/introduction', activeMatch: '/guide/' },
      { text: 'Reference', link: '/reference/', activeMatch: '/reference/' },
    ],
    sidebar: {
      '/guide/': [
        { text: 'Getting Started', items: [
          { text: 'Introduction', link: '/guide/introduction' },
          { text: 'Quick Start', link: '/guide/quick-start' },
          { text: 'Preparing Assets', link: '/guide/assets' },
        ] },
        { text: 'Editing', items: [
          { text: 'Editing Geometry', link: '/guide/editing' },
          { text: 'Booleans', link: '/guide/booleans' },
          { text: 'Traces and Overlaps', link: '/guide/queries' },
          { text: 'Materials', link: '/guide/materials' },
          { text: 'Collision', link: '/guide/collision' },
        ] },
        { text: 'Cutting', items: [
          { text: 'Choosing a Tool', link: '/guide/cutting' },
          { text: 'Incremental Cut', link: '/guide/blade' },
          { text: 'Instant Slice', link: '/guide/slices' },
          { text: 'Separating Pieces', link: '/guide/separation' },
          { text: 'Nested Matter', link: '/guide/nested-matter' },
        ] },
        { text: 'Skinned Meshes', items: [
          { text: 'Animation', link: '/guide/skinned' },
          { text: 'Bones and Weights', link: '/guide/bones' },
          { text: 'Ragdoll', link: '/guide/ragdoll' },
          { text: 'Crowd', link: '/guide/crowd' },
        ] },
        { text: 'Data', items: [
          { text: 'Save and Load', link: '/guide/save' },
          { text: 'Import and Export', link: '/guide/files' },
        ] },
        { text: 'Production', items: [
          { text: 'Performance', link: '/guide/performance' },
          { text: 'Troubleshooting', link: '/guide/troubleshooting' },
        ] },
      ],
      '/reference/': [
        { text: 'Reference', link: '/reference/', items: [
          { text: 'Meshlet Component', link: '/reference/meshlet-component' },
          { text: 'Triangle Array', link: '/reference/triangle-array' },
          { text: 'Blade Component', link: '/reference/blade' },
          { text: 'Booleans, Slices, Separation', link: '/reference/boolean-slice' },
          { text: 'Line Trace', link: '/reference/trace' },
          { text: 'Import and Export', link: '/reference/files' },
          { text: 'Crowd', link: '/reference/crowd' },
          { text: 'Data Asset and Conversion', link: '/reference/data-asset' },
          { text: 'Shared Types', link: '/reference/types' },
        ] },
        { text: 'Console Variables', link: '/reference/console' },
      ],
    },
  },
})
