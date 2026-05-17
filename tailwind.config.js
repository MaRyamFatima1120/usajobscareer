module.exports = {
  content: ["./templates/**/*.html", "./index.html", "./js/*.js", "./css/*.css"],
  theme: {
    extend: {
      colors: {
        // Primary Colors - Federal Navy
        primary: {
          DEFAULT: "#1B365D", // federal-navy
          50: "#F0F4F8", // federal-navy-50
          100: "#D9E2EC", // federal-navy-100
          200: "#BCCCDC", // federal-navy-200
          300: "#9FB3C8", // federal-navy-300
          400: "#829AB1", // federal-navy-400
          500: "#627D98", // federal-navy-500
          600: "#486581", // federal-navy-600
          700: "#334E68", // federal-navy-700
          800: "#243B53", // federal-navy-800
          900: "#1B365D", // federal-navy-900
        },
        // Secondary Colors - Premium Gold
        secondary: {
          DEFAULT: "#C9A961", // premium-gold
          50: "#FDF8F0", // premium-gold-50
          100: "#FAF0D9", // premium-gold-100
          200: "#F5E1B3", // premium-gold-200
          300: "#F0D28D", // premium-gold-300
          400: "#EBC367", // premium-gold-400
          500: "#E6B441", // premium-gold-500
          600: "#D4A235", // premium-gold-600
          700: "#C9A961", // premium-gold-700
          800: "#A08A4E", // premium-gold-800
          900: "#776B3B", // premium-gold-900
        },
        // Accent Colors - Strategic Blue
        accent: {
          DEFAULT: "#2563EB", // blue-600
          50: "#EFF6FF", // blue-50
          100: "#DBEAFE", // blue-100
          200: "#BFDBFE", // blue-200
          300: "#93C5FD", // blue-300
          400: "#60A5FA", // blue-400
          500: "#3B82F6", // blue-500
          600: "#2563EB", // blue-600
          700: "#1D4ED8", // blue-700
          800: "#1E40AF", // blue-800
          900: "#1E3A8A", // blue-900
        },
        // Background Colors
        background: "#FAFBFC", // slate-50
        surface: "#F1F5F9", // slate-100
        // Text Colors
        text: {
          primary: "#1E293B", // slate-800
          secondary: "#64748B", // slate-500
        },
        // Status Colors
        success: {
          DEFAULT: "#059669", // emerald-600
          50: "#ECFDF5", // emerald-50
          100: "#D1FAE5", // emerald-100
          500: "#10B981", // emerald-500
          600: "#059669", // emerald-600
        },
        warning: {
          DEFAULT: "#D97706", // amber-600
          50: "#FFFBEB", // amber-50
          100: "#FEF3C7", // amber-100
          500: "#F59E0B", // amber-500
          600: "#D97706", // amber-600
        },
        error: {
          DEFAULT: "#DC2626", // red-600
          50: "#FEF2F2", // red-50
          100: "#FEE2E2", // red-100
          500: "#EF4444", // red-500
          600: "#DC2626", // red-600
        },
        // Border Colors
        border: {
          DEFAULT: "#E2E8F0", // slate-200
          light: "#F1F5F9", // slate-100
        },
      },
      fontFamily: {
        inter: ['Inter', 'sans-serif'],
        'source-sans': ['Inter', 'sans-serif'],
        playfair: ['Inter', 'sans-serif'],
        headline: ['Inter', 'sans-serif'],
        body: ['Inter', 'sans-serif'],
        accent: ['Inter', 'sans-serif'],
      },
      fontWeight: {
        'headline-regular': '400',
        'headline-semibold': '600',
        'headline-bold': '700',
        'body-regular': '400',
        'body-medium': '500',
        'accent-semibold': '600',
      },
      boxShadow: {
        'subtle': '0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06)',
        'strong': '0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05)',
      },
      transitionDuration: {
        'smooth': '300ms',
        'meaningful': '400ms',
      },
      transitionTimingFunction: {
        'smooth': 'ease-in-out',
      },
      spacing: {
        '18': '4.5rem',
        '88': '22rem',
        '128': '32rem',
      },
      borderRadius: {
        'xl': '0.75rem',
        '2xl': '1rem',
      },
      lineHeight: {
        'tight': '1.3',
        'relaxed': '1.6',
      },
    },
  },
  plugins: [],
}