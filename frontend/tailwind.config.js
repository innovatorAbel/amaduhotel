/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      // Semantic design-token integration points (official values pending logo & approved Stitch export)
      colors: {
        brand: {
          primary: 'var(--color-brand-primary)',
          accent: 'var(--color-brand-accent)',
          surface: 'var(--color-brand-surface)',
        },
      },
    },
  },
  plugins: [],
};
