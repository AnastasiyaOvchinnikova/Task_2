import pytest
import requests
from test_data import BASE_URL, REGISTER_ENDPOINT, USER_ENDPOINT
from helpers import generate_new_user_data


@pytest.fixture
def create_new_user():
    """Фикстура: создаёт пользователя, возвращает его данные и токен, после теста удаляет."""
    user_data = generate_new_user_data()
    response = requests.post(f"{BASE_URL}{REGISTER_ENDPOINT}", json=user_data)
    user_data['accessToken'] = response.json().get('accessToken')

    yield user_data

    if user_data.get('accessToken'):
        headers = {'Authorization': user_data['accessToken']}
        requests.delete(f"{BASE_URL}{USER_ENDPOINT}", headers=headers)


@pytest.fixture
def create_order_ingredients():
    """Возвращает список ID ингредиентов: булка + любой другой ингредиент (соус или начинка)."""
    response = requests.get(f"{BASE_URL}/api/ingredients")
    
    # Если API не отвечает — тест упадёт
    assert response.status_code == 200, f"API /api/ingredients вернул {response.status_code}"
    
    ingredients = response.json().get("data", [])
    assert len(ingredients) > 0, "Список ингредиентов пуст"
    
    bun = None
    other_ingredient = None
    
    for ing in ingredients:
        if ing["type"] == "bun" and bun is None:
            bun = ing["_id"]
        elif ing["type"] != "bun" and other_ingredient is None:
            other_ingredient = ing["_id"]
        
        if bun and other_ingredient:
            break
    
    # Если не нашли нужные ингредиенты — тест упадёт
    assert bun is not None, "Не найдена булка (тип 'bun')"
    assert other_ingredient is not None, "Не найден ингредиент не типа 'bun'"
    
    return [bun, other_ingredient]