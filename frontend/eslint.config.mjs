import nextVitals from "eslint-config-next/core-web-vitals";
import nextTs from "eslint-config-next/typescript";

const config = [
  ...nextVitals,
  ...nextTs,
  {
    ignores: [
      ".next/**",
      "node_modules/**",
      "src/lib/api/schema.d.ts",
      "playwright-report/**",
      "test-results/**",
      "next-env.d.ts",
    ],
  },
  {
    files: ["**/*.{ts,tsx}"],
    rules: {
      "@typescript-eslint/no-explicit-any": "error",
      "@typescript-eslint/consistent-type-imports": "error",
      "no-restricted-imports": [
        "error",
        {
          paths: [
            { name: "framer-motion", message: "Proibido (06 §1)." },
            { name: "react-icons", message: "Só lucide-react (07 §5)." },
          ],
        },
      ],
      "jsx-a11y/no-autofocus": "error",
    },
  },
];

export default config;
