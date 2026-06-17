// src/api/auth.js

export const authApi = {
  // Регистрация нового пользователя
  async register(username, name, password) {
    const response = await fetch('http://localhost:8000/user/register/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ UserName: username, name: name, password: password })
    });
    
    const data = await response.json(); // Читаем JSON ровно ОДИН раз
    
    if (!response.ok) {
      throw new Error(data.detail || 'Ошибка регистрации');
    }
    return data;
  },

  // Вход пользователя
  async login(username, password) {
    const response = await fetch('http://localhost:8000/user/login/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ UserName: username, password: password })
    });

    const data = await response.json(); // Читаем JSON ровно ОДИН раз

    if (!response.ok) {
      throw new Error(data.detail || 'Ошибка авторизации');
    }
    return data;
  }
};
