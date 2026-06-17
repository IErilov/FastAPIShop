import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { 
    path: '/', 
    name: 'catalog', 
    // ИСПРАВЛЕНО: Динамический импорт вместо импорта сверху
    component: () => import('../views/feedProduct.vue'),
    meta: { allowedRoles: ['guest', 'user', 'admin'] } 
  },
  { 
    path: '/login', 
    name: 'login', 
    // ИСПРАВЛЕНО: Динамический импорт
    component: () => import('../views/Auth.vue'),
    meta: { allowedRoles: ['guest', 'user', 'admin'] }
  },
  { 
    path: '/admin', 
    name: 'admin', 
    // ИСПРАВЛЕНО: Динамический импорт 
    // (Убедитесь, что имя файла совпадает по регистру: admin.vue или Admin.vue!)
    component: () => import('../views/admin.vue'),
    meta: { allowedRoles: ['admin'] } 
  }
]

export const router = createRouter({
  history: createWebHistory(),
  routes
})

// Глобальный Guard (остается без изменений)
router.beforeEach((to, from, next) => {
  const savedUser = localStorage.getItem('user')
  const currentUser = savedUser ? JSON.parse(savedUser) : { role: 'guest', name: 'Гость' }

  if (to.meta.allowedRoles) {
    const hasAccess = to.meta.allowedRoles.includes(currentUser.role)

    if (!hasAccess) {
      alert(`Доступ запрещен для роли: ${currentUser.role}. Требуются права Администратора.`)
      next(currentUser.role === 'guest' ? { name: 'login' } : { name: 'catalog' })
    } else {
      next()
    }
  } else {
    next()
  }
})
