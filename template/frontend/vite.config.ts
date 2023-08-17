/// <reference types="vite/client" />
/// <reference types="vitest" />

import { defineConfig, loadEnv } from 'vite'
import { resolve, dirname } from 'node:path'
import { fileURLToPath } from 'node:url'
import vue from '@vitejs/plugin-vue'
import VueI18nPlugin from '@intlify/unplugin-vue-i18n/vite'

// https://vitejs.dev/config/
export default ({ mode }) => {
  process.env = { ...process.env, ...loadEnv(mode, process.cwd()) }
  return defineConfig({
    plugins: [
      vue(),
      VueI18nPlugin({
        include: resolve(dirname(fileURLToPath(import.meta.url)), './src/locales/**'),
        defaultSFCLang: 'json5',
      }),
    ],
    resolve: {
      alias: {
        '@': '/src',
      },
    },
    server: {
      host: process.env.VITE_HOST_ENABLE === '1',
      port: 8080,
      proxy: {
        '/api': {
          target: 'http://localhost:3001',
          changeOrigin: true,
          rewrite: (path) => path.replace(/^\/api/, ''),
        },
      },
    },
    test: {
      globals: true,
      environment: 'happy-dom',
      alias: {
        '@': '/src',
      },
      setupFiles: 'vitest.setup.ts',
    },
    build: {
      sourcemap: true,
    },
  })
}
