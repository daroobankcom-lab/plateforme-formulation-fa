import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // "standalone" uniquement pour le build Docker (DOCKER_BUILD=1 dans le Dockerfile) :
  // en local, `npm run start` fonctionne alors sans avertissement.
  output: process.env.DOCKER_BUILD === "1" ? "standalone" : undefined,
  images: { unoptimized: true },
};

export default nextConfig;
