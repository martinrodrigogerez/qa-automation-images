FROM node:24-alpine
WORKDIR /qa
COPY package.json package-lock.json ./
RUN --mount=type=cache,target=/root/.npm npm ci --ignore-scripts --no-audit --no-fund
COPY MetodosFakeStoreAPI.postman_collection.json ./
USER node
ENTRYPOINT ["./node_modules/.bin/newman", "run", "MetodosFakeStoreAPI.postman_collection.json", "--timeout-request", "15000"]
