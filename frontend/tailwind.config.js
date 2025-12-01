/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'deep-violet': {
          50: '#f5f3ff',
          100: '#ede9fe',
          200: '#ddd6fe',
          300: '#c4b5fd',
          400: '#a78bfa',
          500: '#8b5cf6',
          600: '#7c3aed',
          700: '#6d28d9',
          800: '#5b21b6',
          900: '#4c1d95',
          950: '#2e1065',
        },
        'obsidian': {
          50: '#f6f6f7',
          100: '#e1e3e5',
          200: '#c3c6cb',
          300: '#9ea2aa',
          400: '#797e89',
          500: '#5f646f',
          600: '#4b4f59',
          700: '#3e4149',
          800: '#35373e',
          900: '#2f3036',
          950: '#0f0f12',
        },
      },
      backgroundImage: {
        'violet-gradient': 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
        'deep-violet-gradient': 'linear-gradient(180deg, #0f0f12 0%, #1a0b2e 50%, #2d1b4e 100%)',
      },
      backdropBlur: {
        xs: '2px',
      },
    },
  },
  plugins: [],
}
