import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import tailwindcss from '@tailwindcss/vite'
import pkg from './package.json'

export default defineConfig({
  plugins: [vue(), tailwindcss()],
  // The app's version, shown in Settings and compared with the latest release.
  define: { __APP_VERSION__: JSON.stringify(pkg.version) },
  server: {
    // Forward API calls to the FastAPI dev server to avoid CORS setup.
    proxy: { '/api': 'http://127.0.0.1:8000' },
  },
})
