#Stage 1
FROM node:20-alpine AS builder

WORKDIR /app

COPY package*.json ./

RUN npm ci

COPY . .

RUN npm run build

#Stage 2

FROM node:20-alpine

WORKDIR /app

RUN npm install -g vite@5 && npm cache clean --force

COPY --from=builder /app/dist ./dist

COPY vite.preview.config.js ./vite.config.js

EXPOSE 4173

CMD ["vite", "preview", "--host", "0.0.0.0", "--port", "4173"]




