<template>
  <div class="admin-panel">
    <h1>Панель управления товарами</h1>
    
    <div class="admin-layout">
      <!-- Блок создания -->
      <section class="form-section">
        <h2>Добавить новый продукт</h2>
        <form @submit.prevent="handleCreateProduct">
          <input v-model="newProduct.name" placeholder="Название товара" required />
          <input v-model.number="newProduct.price" type="number" placeholder="Цена (руб)" required />
          <button type="submit" class="submit-btn">➕ Сохранить в БД</button>
        </form>
        <p v-if="postResult" class="success-msg">{{ postResult }}</p>
      </section>

      <!-- Блок таблицы для админа -->
      <section class="table-section">
        <h2>Текущая база данных</h2>
        <table class="admin-table">
          <thead>
            <tr>
              <th>ID</th>
              <th>Название</th>
              <th>Цена</th>
              <th>Налог</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="product in allProducts" :key="product.id">
              <td>{{ product.id }}</td>
              <td><strong>{{ product.name }}</strong></td>
              <td>{{ product.price }} ₽</td>
              <td>{{ product.tax }} ₽</td>
            </tr>
          </tbody>
        </table>
      </section>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { productsApi } from '../api/products'

const newProduct = ref({ name: '', price: 0 })
const postResult = ref('')
const allProducts = ref([])

const loadAdminData = async () => {
  try {
    const response = await productsApi.getAll()
    allProducts.value = response.data || response
  } catch (error) {
    console.error('Ошибка админки:', error)
  }
}

const handleCreateProduct = async () => {
  try {
    const response = await fetch('http://localhost:8000/products/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(newProduct.value)
    })
    
    if (response.ok) {
      postResult.value = '✅ Товар добавлен в базу!'
      newProduct.value = { name: '', price: 0 }
      await loadAdminData() // Мгновенно обновляем таблицу админа
    }
  } catch (error) {
    postResult.value = '❌ Ошибка записи'
  }
}

onMounted(() => { loadAdminData() })
</script>

<style scoped>
.admin-layout { display: flex; gap: 40px; margin-top: 20px; flex-wrap: wrap; }
.form-section { flex: 1; min-width: 300px; background: #f8f9fa; padding: 20px; border-radius: 6px; }
.table-section { flex: 2; min-width: 400px; }
form { display: flex; flex-direction: column; gap: 12px; }
input, .submit-btn { padding: 10px; border-radius: 4px; border: 1px solid #ccc; }
.submit-btn { background: #28a745; color: white; border: none; cursor: pointer; }
.admin-table { width: 100%; border-collapse: collapse; }
.admin-table th, .admin-table td { border: 1px solid #ddd; padding: 10px; text-align: left; }
.admin-table th { background: #eee; }
.success-msg { color: green; font-weight: bold; margin-top: 10px; }
</style>
