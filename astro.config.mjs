// @ts-check
import { defineConfig } from 'astro/config';
import node from '@astrojs/node';

export default defineConfig({
  site: 'https://olucycle.app',
  output: 'static',
  adapter: node({ mode: 'standalone' }),
  // No sessions needed – keeps the container free of session files on disk.
  session: false,
  // Keeps the address /datenschutz.html.
  build: { format: 'file' },
  // Lossless minification. The default ('jsx') drops line breaks between inline elements.
  compressHTML: true,
});
