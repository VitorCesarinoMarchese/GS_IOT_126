export default {
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      colors: {
        lunar: {
          950: '#020617',
          900: '#0f172a',
          800: '#1e293b',
          500: '#64748b',
          100: '#e2e8f0'
        },
        mission: {
          primary: '#ef4444',
          red: '#ef4444',
          amber: '#f59e0b',
          green: '#22c55e',
          smoke: '#94a3b8'
        }
      }
    }
  },
  plugins: [],
};
