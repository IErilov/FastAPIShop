<template>
  <section class="catalog-section">
    <h1>Каталог товаров</h1>
    <button @click="handleFetchAllProducts" class="refresh-btn">🔄 Обновить витрину</button>
    
    <div v-if="allProducts.length > 0" class="products-grid">
      <div v-for="product in allProducts" :key="product.id" class="product-card">
        <div class="card-image">📦</div>
        <h3>{{ product.name }}</h3>
        <p class="price">{{ product.price }} руб.</p>
        <span class="tax-badge">Включая налог: {{ product.tax }} руб.</span>
      </div>
    </div>
    <p v-else class="empty-text">Товаров пока нет в наличии.</p>
  </section>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { productsApi } from '../api/products'

const allProducts = ref([])

const handleFetchAllProducts = async () => {
  try {
    const response = await productsApi.getAll()
    allProducts.value = response.data || response
  } catch (error) {
    console.error('Ошибка каталога:', error)
  }
}

onMounted(() => { handleFetchAllProducts() })
</script>

<style scoped>
.products-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 20px; margin-top: 20px; }
.product-card { border: 1px solid #ddd; padding: 15px; border-radius: 8px; text-align: center; background: white; box-shadow: 0 2px 5px rgba(0,0,0,0.05); }
.card-image { font-size: 48px; margin-bottom: 10px; background: #f9f9f9; padding: 20px; border-radius: 6px; }
.price { font-size: 18px; font-weight: bold; color: #2c3e50; }
.tax-badge { color: #888; font-size: 12px; }
.refresh-btn { padding: 8px 16px; cursor: pointer; }
</style>
