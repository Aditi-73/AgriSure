/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      fontFamily: {
        sans: ['Manrope', 'sans-serif'],
        serif: ['DM Serif Text', 'serif'],
      },
      colors: {
        soil: '#775144',
        field: '#2E5A2E',
        crop: '#B1842E',
        rain: '#2F7D9A',
      },
      backgroundImage: {
        'hero-grid': 'radial-gradient(circle at top right, rgba(177,132,46,0.3), transparent 45%), radial-gradient(circle at bottom left, rgba(47,125,154,0.3), transparent 45%)',
      },
      keyframes: {
        rise: {
          '0%': { opacity: 0, transform: 'translateY(12px)' },
          '100%': { opacity: 1, transform: 'translateY(0)' },
        },
      },
      animation: {
        rise: 'rise 0.6s ease-out both',
      },
    },
  },
  plugins: [],
};
