import type { NextConfig } from "next";

const config: NextConfig = {
  output: "standalone",
  distDir: "dist",
  poweredByHeader: false,
  async rewrites() {
    return [{ source: "/health", destination: "/api/health" }];
  },
};

export default config;
