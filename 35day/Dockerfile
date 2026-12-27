#Stage1
FROM node:22-alpine AS builder

WORKDIR /app

COPY package.json package-lock.json* ./

RUN npm install --only=production 

##########
#Stage 2
##########

FROM node:22-alpine
#defining env variables

ENV NODE=production \ PORT=3000

WORKDIR /app

COPY --from=builder --chown=node:node /app ./node_modules 

COPY --chown=node:node . ./

USER node

EXPOSE 3000

CMD ["node", "app.js"]
