import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';

// Phase 1: proxy /api requests to local Django dev server so no production URL is hardcoded.
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:8000',
        changeOrigin: true,
      },
    },
  },
});
