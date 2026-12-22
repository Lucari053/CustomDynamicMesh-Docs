import DefaultTheme from 'vitepress/theme'
import BpGraph from './BpGraph.vue'
import Shot from './Shot.vue'
import './style.css'
export default {
  extends: DefaultTheme,
  enhanceApp({ app }) { app.component('BpGraph', BpGraph).component('Shot', Shot) },
}
