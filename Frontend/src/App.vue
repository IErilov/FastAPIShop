<template>
  <header class="app-header">
    <div class="user-status" :class="currentUser.role">
      Вы вошли как: <strong>{{ currentUser.name }}</strong> (Роль: {{ currentUser.role.toUpperCase() }})
    </div>
    
    <nav>
      <RouterLink to="/" class="nav-link">🛒 Лента товаров</RouterLink>
      
      <!-- Только для Админа -->
      <RouterLink v-if="currentUser.role === 'admin'" to="/admin" class="nav-link">⚙️ Админка</RouterLink>
      
      <!-- Кнопка входа для Гостей, кнопка выхода — для User и Admin -->
      <RouterLink v-if="currentUser.role === 'guest'" to="/login" class="nav-link login-btn">🔑 Войти</RouterLink>
      <button v-else @click="handleLogout" class="logout-btn">🚪 Выйти</button>
    </nav>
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
.app-header { background: #2c3e50; padding: 15px; color: white; display: flex; flex-direction: column; align-items: center; gap: 10px; }
nav { display: flex; gap: 20px; align-items: center; }
.nav-link { color: #ecf0f1; text-decoration: none; font-weight: bold; padding: 5px 10px; border-radius: 4px; }
.nav-link.router-link-active { background: #34495e; color: #42b983; }

/* Стилизация плашек ролей */
.user-status { padding: 4px 12px; border-radius: 20px; font-size: 14px; }
.user-status.admin { background: #e74c3c; color: white; }
.user-status.user { background: #2ecc71; color: white; }
.user-status.guest { background: #7f8c8d; color: white; }

.logout-btn { background: #bdc3c7; color: #2c3e50; border: none; padding: 6px 12px; border-radius: 4px; cursor: pointer; font-weight: bold; }
.logout-btn:hover { background: #95a5a6; }
</style>
