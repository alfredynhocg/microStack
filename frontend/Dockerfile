FROM node:22-alpine AS builder

WORKDIR /app

ARG VITE_AUTH_SERVICE_URL
ARG VITE_CORE_SERVICE_URL
ARG VITE_COMPRAS_SERVICE_URL

ENV VITE_AUTH_SERVICE_URL=$VITE_AUTH_SERVICE_URL
ENV VITE_CORE_SERVICE_URL=$VITE_CORE_SERVICE_URL
ENV VITE_COMPRAS_SERVICE_URL=$VITE_COMPRAS_SERVICE_URL

COPY package.json package-lock.json ./
RUN npm install

COPY . .
RUN npm run build-only

FROM nginx:alpine

COPY --from=builder /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
