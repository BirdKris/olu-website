// @ts-check
import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://olucycle.app',
  output: 'static',
  // Keeps the address /datenschutz.html.
  build: { format: 'file' },
  // Lossless minification. The default ('jsx') drops line breaks between inline elements.
  compressHTML: true,
});
