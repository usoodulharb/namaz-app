FROM node:20-slim AS build
WORKDIR /app
COPY package.json vite.config.js index.html ./
COPY src ./src
RUN npm ci || npm i && npm run build

FROM nginx:1.27-alpine
COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/nginx.conf
EXPOSE 80
