import { defineConfig } from 'vite'
import preact from '@preact/preset-vite'
import { VitePWA } from 'vite-plugin-pwa'

export default defineConfig({
  plugins: [
    preact(),
    VitePWA({
      registerType: 'autoUpdate',
      manifest: { name: 'Synoptic', short_name: 'Synoptic', description: 'A static application shell for reviewing Synoptic workspace data. Workspace data and updates require the Synoptic API.', theme_color: '#0a1017', background_color: '#0a1017', display: 'standalone', start_url: '/' },
      workbox: { navigateFallback: '/index.html', globPatterns: ['**/*.{js,css,html,svg}'] },
    }),
  ],
  server: { port: 5173, proxy: { '/api': 'http://127.0.0.1:8000', '/health': 'http://127.0.0.1:8000' } },
})
