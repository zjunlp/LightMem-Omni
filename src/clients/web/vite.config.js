import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { fileURLToPath } from 'node:url'

export default defineConfig({
  // Replay uses the standalone Node test runner and Playwright.
  test: { exclude: ['**/node_modules/**', '**/dist/**', 'src/features/video_replay/tests/**'] },
  plugins: [react()],
  build: {
    target: 'es2022',
    rollupOptions: {
      input: {
        main: fileURLToPath(new URL('./index.html', import.meta.url)),
        memories: fileURLToPath(new URL('./memories/index.html', import.meta.url)),
        history: fileURLToPath(new URL('./history-demo/index.html', import.meta.url))
      }
    }
  },
  server: {
    host: '0.0.0.0',
    proxy: { '/api': { target: process.env.LIGHTMEM_BACKEND_URL || 'http://127.0.0.1:8000', changeOrigin: true, rewrite: path => path.replace(/^\/api/, '') } }
  }
})
