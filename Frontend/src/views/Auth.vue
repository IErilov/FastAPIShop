<template>
  <div class="auth-container">
    <div class="auth-card">
      <h2>{{ isLoginMode ? 'Вход в систему' : 'Регистрация' }}</h2>
      
      <form @submit.prevent="handleSubmit">
        <!-- Поле "Имя" нужно только при регистрации -->
        <div v-if="!isLoginMode" class="form-group">
          <label>Ваше Имя:</label>
          <input v-model="formData.name" type="text" placeholder="Иван" required />
        </div>

        <div class="form-group">
          <label>Имя пользователя (Логин):</label>
          <input v-model="formData.username" type="text" placeholder="user123" required />
        </div>

        <div class="form-group">
          <label>Пароль:</label>
          <input v-model="formData.password" type="password" placeholder="••••••••" required />
        </div>

        <button type="submit" class="auth-btn">
          {{ isLoginMode ? 'Войти' : 'Создать аккаунт' }}
        </button>
      </form>

      <!-- Вывод ошибок или успеха бэкенда -->
      <p v-if="message" :class="['status-message', isError ? 'error' : 'success']">
        {{ message }}
      </p>

      <div class="toggle-mode">
        <a @click.prevent="toggleMode" href="#">
          {{ isLoginMode ? 'Нет аккаунта? Зарегистрироваться' : 'Уже есть аккаунт? Войти' }}
        </a>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue';
import { authApi } from '../api/auth';
import { useRouter } from 'vue-router';

const router = useRouter();
const isLoginMode = ref(true); // true = Вход, false = Регистрация
const message = ref('');
const isError = ref(false);

const formData = reactive({
  username: '',
  name: '',
  password: ''
});

const toggleMode = () => {
  isLoginMode.value = !isLoginMode.value;
  message.value = '';
  formData.username = '';
  formData.name = '';
  formData.password = '';
};

const handleSubmit = async () => {
  message.value = '';
  isError.value = false;

  try {
    if (isLoginMode.value) {
      // Логика Входа
      const result = await authApi.login(formData.username, formData.password);
      message.value = `Успешно! ${result.message}`;
      
      // Сохраняем имя вошедшего в localStorage, чтобы приложение помнило сессию
      localStorage.setItem('user', JSON.stringify(result.user));
      
      // Перенаправляем админа в админку, а обычного юзера на ленту
      router.push(formData.username === 'admin' ? '/admin' : '/');
    } else {
      // Логика Регистрации
      const result = await authApi.register(formData.username, formData.name, formData.password);
      message.value = '🎉 Регистрация успешна! Теперь вы можете войти.';
      isLoginMode.value = true; // Переключаем на форму входа
    }
  } catch (err) {
    isError.value = true;
    message.value = err.message;
  }
};
</script>

<style scoped>
.auth-container { display: flex; justify-content: center; align-items: center; min-height: 70vh; }
.auth-card { background: #fff; padding: 30px; border-radius: 8px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); width: 100%; max-width: 400px; }
h2 { text-align: center; margin-bottom: 20px; color: #333; }
.form-group { display: flex; flex-direction: column; gap: 5px; margin-bottom: 15px; }
input { padding: 10px; border: 1px solid #ddd; border-radius: 4px; font-size: 14px; }
.auth-btn { width: 100%; padding: 12px; background: #007bff; color: white; border: none; border-radius: 4px; font-weight: bold; cursor: pointer; margin-top: 10px; }
.auth-btn:hover { background: #0056b3; }
.toggle-mode { text-align: center; margin-top: 15px; }
.toggle-mode a { color: #007bff; text-decoration: none; font-size: 14px; }
.status-message { text-align: center; font-weight: bold; margin-top: 15px; padding: 8px; border-radius: 4px; }
.error { background: #f8d7da; color: #721c24; }
.success { background: #d4edda; color: #155724; }
</style>
