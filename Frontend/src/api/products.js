import axios from 'axios'

// Создаем инстанс axios с базовым URL вашего FastAPI
const apiClient = axios.create({
  baseURL: 'http://127.0.0.1:8000', 
  headers: {
    'Content-Type': 'application/json'
  }
})

export const productsApi = {
  // НОВЫЙ GET-запрос: получение всех продуктов (соответствует @app.get("/products/"))
   async getAll() {
    const response = await fetch('http://localhost:8000/products/')
    const data = await response.json()
    return { data } // Чтобы обернуть в объект .data для вашего компонента
  },

  // POST-запрос: создание продукта (соответствует @app.post("/products/"))
  create(productData) {
    return apiClient.post('/products/', productData)
  }
}