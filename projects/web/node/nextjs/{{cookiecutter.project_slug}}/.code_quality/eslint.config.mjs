import nextVitals from "eslint-config-next/core-web-vitals";
import nextTypescript from "eslint-config-next/typescript";

const config = [
  { ignores: ["dist/", "node_modules/", "coverage/", "next-env.d.ts"] },
  ...nextVitals,
  ...nextTypescript,
  {
    rules: {
      eqeqeq: "error",
      "prefer-const": "error",
    },
  },
];

export default config;
