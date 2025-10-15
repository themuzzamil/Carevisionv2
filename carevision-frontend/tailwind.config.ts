import { type Config } from "tailwindcss";

const config: Config = {
  darkMode: "class",
  content: [
    "./pages/**/*.{ts,tsx}",
    "./components/**/*.{ts,tsx}",
    "./app/**/*.{ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: "#1A73E8",
        secondary: "#60A5FA",
        background: "#f9fafc",
        card: "#ffffff",
      },
    },
  },
  plugins: [require("tailwindcss-animate")],
};

export default config;
