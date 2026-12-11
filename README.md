# otus_gerasimowa — автотесты (API + UI)

Автотесты для двух веб-приложений:

- **UI:** [Saucedemo](https://www.saucedemo.com/) — демо-интернет-магазин (логин, корзина, оформление заказа). UI-тесты на Playwright.
- **API:** [FakeRestAPI](https://fakerestapi.azurewebsites.net/api/v1/) — публичный REST-сервис (users, authors, books). API-тесты на pytest + Faker.

CI/CD — Jenkins Pipeline, отчёты — Allure.

## Стек

Python 3.x, pytest, Playwright (Chromium), Faker, Jenkins, Docker, Allure Report, flake8.

## Запуск локально

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows (MINGW64)
pip install -r requirements.txt

pytest api_tests/   # API-тесты
pytest ui_tests/    # UI-тесты

При первом запуске: playwright install chromium.
```

### Запуск в Jenkins

Пайплайн в Jenkinsfile (ветка jenkins): checkout → установка зависимостей → API-тесты → UI-тесты в Docker-контейнере `mcr.microsoft.com/playwright/python:v1.65.2-jammy` → Allure-отчёт.

### Allure-отчёт

```bash
allure serve allure-results
```

### Структура проекта

- `api_tests/` — API-тесты FakeRestAPI (users, authors, books): позитивные и негативные сценарии, граничные значения
- `ui_tests/` — UI-тесты Saucedemo: авторизация, корзина, оформление заказа
- `conftest.py` — фикстуры (HTTP-клиент, браузер, Allure)
- `endpoints.py` — URL и методы API
- `Jenkinsfile` — CI/CD пайплайн
- `.flake8` — конфигурация линтера
