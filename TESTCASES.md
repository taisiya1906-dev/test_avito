# Тест-кейсы для микросервиса объявлений Avito

## API Endpoints

### 1. Создание объявления (POST /api/1/item)
**URL:** `POST https://qa-internship.avito.com/api/1/item`

#### 1.1 Успешное создание объявления
- **Тестовые данные:**
```json
{
  "sellerID": 123456,
  "name": "Test Item",
  "price": 1000,
  "statistics": {
    "likes": 10,
    "viewCount": 100,
    "contacts": 5
  }
}