# étape 1 : Node transforme le code Vue en fichiers HTML, CSS et JS
FROM node:lts-alpine AS build
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
# en local, l'API est sur le port 5000
ENV VITE_API_URL=http://localhost:5000
RUN npm run build

# étape 2 : Nginx distribue seulement le résultat
FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
