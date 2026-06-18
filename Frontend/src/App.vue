<template>
  <header class="app-header">
    <div class="header-container">
      <!-- Логотип проекта -->
      <div class="logo">
        <span class="logo-icon">icon</span>
        <span class="logo-text">Shop</span>
      </div>
      
      <!-- Навигационная панель -->
      <nav class="nav-menu">
        <RouterLink to="/" class="nav-link">Лента товаров</RouterLink>
        
        <!-- Только для Админа -->
        <RouterLink v-if="currentUser.role === 'admin'" to="/admin" class="nav-link">Админка</RouterLink>
        
        <!-- Зона авторизации -->
        <div class="user-actions">
          <!-- Отображение имени пользователя (для User и Admin) -->
          <span v-if="currentUser.role !== 'guest'" class="user-tag">
            {{ currentUser.name }}
          </span>

          <!-- Кнопка входа для Гостей, кнопка выхода — для остальных -->
          <RouterLink v-if="currentUser.role === 'guest'" to="/login" class="nav-link login-btn">
            Войти
          </RouterLink>
          <button v-else @click="handleLogout" class="logout-btn">
            Выйти
          </button>
        </div>
      </nav>
    </div>
  </header>

  <main class="main-content">
    <RouterView />
  </main>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'

const router = useRouter()
const route = useRoute()

// По умолчанию создаем объект анонимного Гостя
const currentUser = ref({ role: 'guest', name: 'Аноним' })

const updateUserData = () => {
  const savedUser = localStorage.getItem('user')
  if (savedUser) {
    currentUser.value = JSON.parse(savedUser)
  } else {
    currentUser.value = { role: 'guest', name: 'Аноним' }
  }
}

watch(() => route.path, () => { updateUserData() })
onMounted(() => { updateUserData() })

const handleLogout = () => {
  localStorage.removeItem('user')
  updateUserData()
  router.push({ name: 'login' })
}
</script>

<style scoped>
/* Шапка адаптирована под общие CSS-переменные темы */
.app-header {
  background-color: var(--btn-bg);
  border-bottom: 1px solid var(--btn-border, rgba(255, 255, 255, 0.08));
  position: sticky;
  top: 0;
  z-index: 100;
  backdrop-filter: blur(8px);
}

.header-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 14px 20px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
}

.logo {
  display: flex;
  align-items: center;
  gap: 8px;
  font-weight: 800;
  font-size: 1.25rem;
  color: var(--text-color);
}

.nav-menu {
  display: flex;
  gap: 24px;
  align-items: center;
}

.nav-link {
  color: var(--text-color);
  text-decoration: none;
  font-weight: 500;
  font-size: 0.95rem;
  padding: 8px 14px;
  border-radius: 8px;
  transition: all 0.2s ease;
  opacity: 0.85;
}

.nav-link:hover {
  opacity: 1;
  background: rgba(66, 185, 131, 0.1);
}

/* Активное состояние ссылок роутера */
.nav-link.router-link-active {
  background: rgba(66, 185, 131, 0.15);
  color: #42b983 !important;
  font-weight: 600;
  opacity: 1;
}

/* Контейнер для пользователя и кнопок */
.user-actions {
  display: flex;
  align-items: center;
  gap: 16px;
  border-left: 1px solid rgba(128, 128, 128, 0.2);
  padding-left: 16px;
}

.user-tag {
  font-size: 0.9rem;
  font-weight: 500;
  color: var(--text-color);
  opacity: 0.9;
}

/* Стильная кнопка входа */
.login-btn {
  background-color: #42b983;
  color: white !important;
  font-weight: 600;
}

.login-btn:hover {
  background-color: #3aa876;
}

/* Кнопка выхода */
.logout-btn {
  background: #42b983;
  color: white;
  border: none;
  padding: 8px 16px;
  border-radius: 8px;
  cursor: pointer;
  font-size: 0.9rem;
  font-weight: 600;
  transition: background 0.2s, transform 0.1s;
}

.logout-btn:hover {
  background: #e03d3d;
}

.logout-btn:active {
  transform: scale(0.98);
}

/* Сетка контента */
.main-content {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

/* Адаптивность для мобильных экранов */
@media (max-width: 640px) {
  .header-container {
    flex-direction: column;
    gap: 12px;
    padding: 12px 16px;
  }
  
  .nav-menu {
    width: 100%;
    justify-content: space-between;
    gap: 8px;
  }
  
  .user-actions {
    border-left: none;
    padding-left: 0;
    gap: 12px;
  }
}
</style>
