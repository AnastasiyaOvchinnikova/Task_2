BASE_URL = "https://stellarburgers.education-services.ru"

# === Эндпоинты ===
REGISTER_ENDPOINT = "/api/auth/register"
LOGIN_ENDPOINT = "/api/auth/login"
USER_ENDPOINT = "/api/auth/user"
ORDERS_ENDPOINT = "/api/orders"

# === Сообщения об ошибках ===
ERROR_USER_EXISTS = "User already exists"
ERROR_MISSING_FIELDS = "Email, password and name are required fields"
ERROR_AUTH_FAILED = "email or password are incorrect"
ERROR_UNAUTHORISED = "You should be authorised"
ERROR_NO_INGREDIENTS = "Ingredient ids must be provided"

# === Тестовые данные ===
# Невалидные данные для негативных тестов
INVALID_INGREDIENTS_HASH = ["invalid_hash_123"]