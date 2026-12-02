# описание эндпоинтов
import allure
from config import Config

BASE_URL = Config.API_BASE_URL


class ApiEndpoints:
    USERS = "Users"
    BOOKS = "Books"
    AUTHORS = "Authors"

    # ---------- Users ----------
    @staticmethod
    def get_all_users(client):
        with allure.step("GET /Users"):
            return client.get(f"{BASE_URL}{ApiEndpoints.USERS}")

    @staticmethod
    def get_user_by_id(client, user_id):
        with allure.step(f"GET /Users/{user_id}"):
            return client.get(f"{BASE_URL}{ApiEndpoints.USERS}/{user_id}")

    @staticmethod
    def create_user(client, data):
        with allure.step("POST /Users"):
            return client.post(f"{BASE_URL}{ApiEndpoints.USERS}", json=data)

    @staticmethod
    def update_user(client, user_id, data):
        with allure.step(f"PUT /Users/{user_id}"):
            return client.put(f"{BASE_URL}{ApiEndpoints.USERS}/{user_id}", json=data)

    @staticmethod
    def delete_user(client, user_id):
        with allure.step(f"DELETE /Users/{user_id}"):
            return client.delete(f"{BASE_URL}{ApiEndpoints.USERS}/{user_id}")

    # ---------- Books (бывшие items) ----------
    @staticmethod
    def get_all_books(client):
        with allure.step("GET /Books"):
            return client.get(f"{BASE_URL}{ApiEndpoints.BOOKS}")

    @staticmethod
    def create_book(client, data):
        with allure.step("POST /Books"):
            return client.post(f"{BASE_URL}{ApiEndpoints.BOOKS}", json=data)

    # ---------- Authors (бывшие comments) ----------
    @staticmethod
    def get_all_authors(client):
        with allure.step("GET /Authors"):
            return client.get(f"{BASE_URL}{ApiEndpoints.AUTHORS}")

    @staticmethod
    def create_author(client, data):
        with allure.step("POST /Authors"):
            return client.post(f"{BASE_URL}{ApiEndpoints.AUTHORS}", json=data)


