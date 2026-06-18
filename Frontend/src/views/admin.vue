<template>
  <div class="admin-panel">
    <h1 class="admin-title">Панель управления товарами</h1>
    
    <div class="admin-layout">
      <!-- Блок создания -->
      <section class="form-section">
        <h2>Добавить новый продукт</h2>
        <form @submit.prevent="handleCreateProduct" class="product-form">
          <div class="form-group">
            <input v-model="newProduct.name" placeholder="Название товара" required class="form-input" />
          </div>
          <div class="form-group">
            <input v-model.number="newProduct.price" type="number" placeholder="Цена (руб)" required class="form-input" />
          </div>
          <button type="submit" class="submit-btn">+ Сохранить в БД</button>
        </form>
        <p v-if="postResult" class="success-msg" :class="{ 'error': postResult.includes('❌') }">
          {{ postResult }}
        </p>
      </section>

      <!-- Блок таблицы для админа -->
      <section class="table-section">
        <h2>Текущая база данных</h2>
        <div class="table-wrapper">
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
                <td class="td-id">{{ product.id }}</td>
                <td class="td-name"><strong>{{ product.name }}</strong></td>
                <td class="td-price">{{ product.price.toLocaleString() }} ₽</td>
                <td class="td-tax">{{ product.tax ? product.tax.toLocaleString() + ' ₽' : '—' }}</td>
              </tr>
            </tbody>
          </table>
        </div>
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
.admin-panel {
  padding: 20px 0;
}

.admin-title {
  font-size: 2rem;
  font-weight: 700;
  margin-bottom: 24px;
}

h2 {
  font-size: 1.25rem;
  font-weight: 600;
  margin-top: 0;
  margin-bottom: 20px;
}

.admin-layout {
  display: flex;
  gap: 32px;
  flex-wrap: wrap;
}

/* Секция формы создания */
.form-section {
  flex: 1;
  min-width: 320px;
  background: var(--btn-bg);
  border: 1px solid var(--btn-border, rgba(255, 255, 255, 0.08));
  padding: 24px;
  border-radius: 12px;
  height: fit-content;
}

.product-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.form-input {
  width: 100%;
  padding: 12px 16px;
  border-radius: 8px;
  border: 1px solid var(--btn-border, rgba(255, 255, 255, 0.15));
  background: rgba(0, 0, 0, 0.1);
  color: var(--text-color);
  font-family: inherit;
  font-size: 0.95rem;
  box-sizing: border-box;
  transition: border-color 0.2s, box-shadow 0.2s;
}

@media (prefers-color-scheme: light) {
  .form-input {
    background: #ffffff;
  }
}

.form-input:focus {
  outline: none;
  border-color: #42b983;
  box-shadow: 0 0 0 3px rgba(66, 185, 131, 0.15);
}

.submit-btn {
  padding: 12px;
  border-radius: 8px;
  background: #42b983;
  color: white !important;
  border: none;
  cursor: pointer;
  font-weight: 600;
  font-size: 0.95rem;
  transition: background 0.2s, transform 0.1s;
}

.submit-btn:hover {
  background: #3aa876;
}

.submit-btn:active {
  transform: scale(0.99);
}

/* Сообщения об операции */
.success-msg {
  color: #42b983;
  font-weight: 600;
  margin-top: 14px;
  margin-bottom: 0;
  font-size: 0.95rem;
}

.success-msg.error {
  color: #ef4949;
}

/* Секция таблицы базы данных */
.table-section {
  flex: 2;
  min-width: 450px;
}

.table-wrapper {
  width: 100%;
  overflow-x: auto;
  border-radius: 12px;
  border: 1px solid var(--btn-border, rgba(255, 255, 255, 0.08));
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
}

.admin-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.95rem;
  text-align: left;
}

.admin-table th, 
.admin-table td {
  padding: 14px 16px;
  border-bottom: 1px solid var(--btn-border, rgba(255, 255, 255, 0.08));
}

.admin-table th {
  background: rgba(0, 0, 0, 0.15);
  font-weight: 600;
  color: var(--text-color);
}

@media (prefers-color-scheme: light) {
  .admin-table th {
    background: #f8fafc;
  }
}

.admin-table tbody tr:hover {
  background: rgba(66, 185, 131, 0.03);
}

.td-id {
  color: rgba(var(--text-color), 0.5);
  font-size: 0.85rem;
  font-family: monospace;
}

.td-price {
  font-weight: 600;
  color: #42b983;
}

@media (prefers-color-scheme: light) {
  .td-price {
    color: #2c6e49;
  }
}

.td-tax {
  color: rgba(var(--text-color), 0.6);
}

/* Дополнительная адаптивность */
@media (max-width: 768px) {
  .admin-layout {
    flex-direction: column;
    gap: 24px;
  }
  .table-section {
    min-width: 100%;
  }
}
</style>
