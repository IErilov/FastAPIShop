<template>
  <section class="catalog-section">
    <div class="catalog-header">
      <h1>Каталог товаров</h1>
      <button 
        @click="handleFetchAllProducts" 
        :disabled="isLoading" 
        class="refresh-btn"
      >
        <span class="btn-icon" :class="{ 'spinning': isLoading }">🔄</span>
        {{ isLoading ? 'Загрузка...' : 'Обновить витрину' }}
      </button>
    </div>

    <!-- Состояние загрузки (скелетоны) -->
    <div v-if="isLoading && allProducts.length === 0" class="products-grid">
      <div v-for="n in 4" :key="n" class="product-card skeleton">
        <div class="card-image"></div>
        <div class="skeleton-line title"></div>
        <div class="skeleton-line price"></div>
      </div>
    </div>

    <!-- Сетка товаров -->
    <div v-else-if="allProducts.length > 0" class="products-grid">
      <div v-for="product in allProducts" :key="product.id" class="product-card">
        <div class="card-image">
          <img v-if="product.image" :src="product.image" :alt="product.name" />
          <span v-else class="fallback-icon">📦</span>
        </div>
        <div class="card-content">
          <h3 class="product-title">{{ product.name }}</h3>
          <div class="card-footer">
            <p class="price">{{ product.price.toLocaleString() }} ₽</p>
            <span class="tax-badge">вкл. НДС</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Пустая витрина -->
    <div v-else class="empty-state">
      <div class="empty-icon">📭</div>
      <p class="empty-text">Товаров пока нет в наличии.</p>
      <p class="empty-subtext">Попробуйте обновить витрину чуть позже.</p>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { productsApi } from '../api/products'

const allProducts = ref([])
const isLoading = ref(false)

const handleFetchAllProducts = async () => {
  isLoading.value = true
  try {
    const response = await productsApi.getAll()
    allProducts.value = response.data || response
  } catch (error) {
    console.error('Ошибка каталога:', error)
  } finally {
    isLoading.value = false
  }
}

onMounted(() => {
  handleFetchAllProducts()
})
</script>

<style scoped>
.catalog-section {
  max-width: 1200px;
  margin: 0 auto;
  padding: 40px 20px;
}

/* Шапка каталога */
.catalog-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 32px;
  gap: 16px;
  flex-wrap: wrap;
}

.catalog-header h1 {
  font-size: 2rem;
  font-weight: 700;
  margin: 0;
}

/* Кнопка обновления */
.refresh-btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 10px 20px;
  font-size: 0.95rem;
  font-weight: 500;
  border-radius: 8px;
  cursor: pointer;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
}

.refresh-btn:hover:not(:disabled) {
  opacity: 0.9;
  transform: translateY(-1px);
}

.refresh-btn:active:not(:disabled) {
  transform: translateY(0);
}

.refresh-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-icon {
  display: inline-block;
}

.btn-icon.spinning {
  animation: spin 1s linear infinite;
}

/* Красивая адаптивная сетка */
.products-grid {
  display: grid;
  /* Сетка автоматически выстраивает карточки минимум 240px, заполняя все пространство */
  grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
  gap: 24px;
}

/* Изящная карточка товара */
.product-card {
  display: flex;
  flex-direction: column;
  background: rgba(255, 255, 255, 0.03); /* Полупрозрачный фон для темной темы */
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 12px;
  overflow: hidden;
  transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
}

/* Переопределение фона карточки для светлой темы */
@media (prefers-color-scheme: light) {
  .product-card {
    background: #ffffff;
    border-color: #eef2f5;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.03);
  }
}

.product-card:hover {
  transform: translateY(-4px);
  border-color: #42b983; /* Цвет вашей основной ссылки из глобальных стилей */
  box-shadow: 0 12px 24px rgba(0, 0, 0, 0.15);
}

/* Зона изображения */
.card-image {
  aspect-ratio: 4 / 3;
  background: rgba(0, 0, 0, 0.15);
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  overflow: hidden;
}

@media (prefers-color-scheme: light) {
  .card-image {
    background: #f8fafc;
  }
}

.card-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.fallback-icon {
  font-size: 40px;
  filter: drop-shadow(0 4px 6px rgba(0,0,0,0.1));
}

/* Контентная часть карточки */
.card-content {
  padding: 16px;
  display: flex;
  flex-direction: column;
  flex-grow: 1;
}

.product-title {
  font-size: 1.1rem;
  font-weight: 600;
  margin: 0 0 12px 0;
  line-height: 1.4;
  /* Ограничение текста двумя строками с троеточием */
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  height: 3.08rem; 
}

.card-footer {
  margin-top: auto;
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 8px;
}

.price {
  font-size: 1.25rem;
  font-weight: 700;
  color: #42b983; /* Приятный изумрудный цвет из вашего брендбука */
  margin: 0;
  line-height: 1;
}

@media (prefers-color-scheme: light) {
  .price {
    color: #2c6e49;
  }
}

.tax-badge {
  font-size: 0.75rem;
  color: rgba(255, 255, 255, 0.4);
  font-weight: 400;
}

@media (prefers-color-scheme: light) {
  .tax-badge {
    color: #718096;
  }
}

/* Красивое пустое состояние */
.empty-state {
  text-align: center;
  padding: 60px 20px;
  background: rgba(255, 255, 255, 0.02);
  border-radius: 16px;
  border: 2px dashed rgba(255, 255, 255, 0.08);
  margin-top: 20px;
}

@media (prefers-color-scheme: light) {
  .empty-state {
    background: #f8fafc;
    border-color: #e2e8f0;
  }
}

.empty-icon {
  font-size: 48px;
  margin-bottom: 16px;
}

.empty-text {
  font-size: 1.2rem;
  font-weight: 600;
  margin: 0 0 8px 0;
}

.empty-subtext {
  font-size: 0.9rem;
  color: rgba(255, 255, 255, 0.5);
  margin: 0;
}

@media (prefers-color-scheme: light) {
  .empty-subtext {
    color: #64748b;
  }
}

/* Скелетоны для плавной загрузки */
.skeleton .skeleton-line {
  background: linear-gradient(90deg, rgba(255,255,255,0.05) 25%, rgba(255,255,255,0.1) 50%, rgba(255,255,255,0.05) 75%);
  background-size: 200% 100%;
  animation: loadingSkeleton 1.5s infinite;
  border-radius: 4px;
}

@media (prefers-color-scheme: light) {
  .skeleton .skeleton-line {
    background: linear-gradient(90deg, #f1f5f9 25%, #e2e8f0 50%, #f1f5f9 75%);
    background-size: 200% 100%;
  }
}

.skeleton-line.title {
  height: 20px;
  margin: 16px;
  width: 80%;
}

.skeleton-line.price {
  height: 24px;
  margin: 0 16px 16px 16px;
  width: 40%;
}

/* Анимации */
@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

@keyframes loadingSkeleton {
  0% { background-position: 200% 0; }
  100% { background-position: -200% 0; }
}
</style>
