# Используем официальный Node.js образ
FROM node:20-alpine

WORKDIR /app

# Копируем файлы конфигурации пакетов
COPY package*.json ./

# Устанавливаем зависимости
RUN npm install

# Копируем весь код фронтенда
COPY . .

# Открываем порт для Vite
EXPOSE 5173

# Запускаем сервер разработки с флагом --host
CMD ["npm", "run", "dev", "--", "--host"]
