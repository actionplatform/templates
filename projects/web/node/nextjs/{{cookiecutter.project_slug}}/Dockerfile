FROM node:{{ cookiecutter._node_version }}-alpine AS deps
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci

FROM deps AS build
COPY next.config.ts tsconfig.json ./
COPY app app
COPY lib lib
RUN mkdir -p public && npm run build

FROM node:{{ cookiecutter._node_version }}-alpine
WORKDIR /app
ENV NODE_ENV=production PORT=8000 HOSTNAME=0.0.0.0 NEXT_TELEMETRY_DISABLED=1
COPY --from=build --chown=node:node /app/dist/standalone ./
COPY --from=build --chown=node:node /app/dist/static ./dist/static
USER node
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s CMD node -e "fetch('http://127.0.0.1:'+process.env.PORT+'/health').then(r=>process.exit(r.ok?0:1),()=>process.exit(1))"
CMD ["node", "server.js"]
