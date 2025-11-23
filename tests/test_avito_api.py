import requests
import random
import re
import pytest

BASE_URL = "https://qa-internship.avito.com"


def extract_ad_id_from_response(response_text):
    """Извлекает ID объявления из текста ответа"""
    match = re.search(r'([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})', response_text)
    return match.group(1) if match else None


class TestAvitoAPI:
    """Набор тестов для API микросервиса объявлений"""

    def setup_method(self):
        """Подготовка перед каждым тестом"""
        self.seller_id = random.randint(111111, 999999)
        self.created_ad_ids = []

    def test_create_ad_success(self):
        """Тест успешного создания объявления"""
        ad_data = {
            "sellerID": self.seller_id,
            "name": "Test Item",
            "price": 1000,
            "statistics": {
                "likes": 10,
                "viewCount": 100,
                "contacts": 5
            }
        }

        response = requests.post(f"{BASE_URL}/api/1/item", json=ad_data)

        assert response.status_code == 200
        assert "status" in response.json()

        ad_id = extract_ad_id_from_response(response.text)
        assert ad_id is not None, "ID объявления не найден в ответе"

        self.created_ad_ids.append(ad_id)
        return ad_id

    def test_create_ad_invalid_data(self):
        """Тест создания объявления с невалидными данными"""
        response = requests.post(f"{BASE_URL}/api/1/item", json={})

        assert response.status_code == 400

    def test_get_ad_by_id_success(self):
        """Тест получения существующего объявления по ID"""
        # Сначала создаем объявление
        ad_id = self.test_create_ad_success()

        # Затем получаем его
        response = requests.get(f"{BASE_URL}/api/1/item/{ad_id}")

        assert response.status_code == 200

        ad_data = response.json()
        assert isinstance(ad_data, list)
        assert len(ad_data) == 1
        assert ad_data[0]["id"] == ad_id
        assert ad_data[0]["sellerId"] == self.seller_id

    def test_get_ad_not_found(self):
        """Тест получения несуществующего объявления"""
        response = requests.get(f"{BASE_URL}/api/1/item/nonexistent-id")

        assert response.status_code == 400

    def test_get_ads_by_seller(self):
        """Тест получения объявлений продавца"""
        # Создаем два объявления для одного продавца
        self.test_create_ad_success()
        self.test_create_ad_success()

        response = requests.get(f"{BASE_URL}/api/1/{self.seller_id}/item")

        assert response.status_code == 200

        ads_data = response.json()
        assert isinstance(ads_data, list)
        assert len(ads_data) == 2

        for ad in ads_data:
            assert ad["sellerId"] == self.seller_id


def test_api_connectivity():
    """Тест доступности API"""
    response = requests.get(BASE_URL)
    assert response.status_code is not None


if __name__ == "__main__":
    # Запуск тестов вручную
    test_api_connectivity()
    print("Тест доступности API пройден")

    test_class = TestAvitoAPI()
    test_class.setup_method()

    # Запускаем основные тесты
    test_class.test_create_ad_success()
    print("Тест создания объявления пройден")

    test_class.test_get_ad_by_id_success()
    print("Тест получения объявления пройден")

    test_class.test_get_ads_by_seller()
    print("Тест получения объявлений продавца пройден")

    print("Все основные тесты пройдены успешно!")