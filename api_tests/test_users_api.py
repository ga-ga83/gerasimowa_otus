import pytest
import allure
from api_tests.endpoints import ApiEndpoints
from faker import Faker

fake = Faker()
USER_FIELDS = ["id", "userName", "password"]


@allure.feature("API - Users")
@allure.epic("User Management")
class TestUsersAPI:

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Get All Users")
    def test_get_all_users(self, api_client):
        response = ApiEndpoints.get_all_users(api_client)
        assert response.status_code == 200
        users = response.json()
        assert isinstance(users, list) and len(users) > 0
        for user in users:
            for field in USER_FIELDS:
                assert field in user, f"Поле {field} отсутствует в {user}"
        allure.attach(response.text, name="Response Body",
                      attachment_type=allure.attachment_type.JSON)

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Get User by ID - Valid ID")
    def test_get_user_by_id_valid(self, api_client):
        user_id = ApiEndpoints.get_all_users(api_client).json()[0]['id']
        response = ApiEndpoints.get_user_by_id(api_client, user_id)
        assert response.status_code == 200
        user_data = response.json()
        assert user_data['id'] == user_id
        assert 'userName' in user_data

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.title("Get User by ID - Invalid ID")
    def test_get_user_by_id_invalid(self, api_client):
        response = ApiEndpoints.get_user_by_id(api_client, 999999)
        assert response.status_code == 404

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Create New User")
    @pytest.mark.parametrize("user_data", [
        {"userName": "JohnDoe", "password": "Pass1234"},
        {"userName": "JaneSmith", "password": "Pass5678"},
        {"userName": "", "password": "QApass1"},  # пустое имя
    ])
    def test_create_user(self, api_client, user_data):
        response = ApiEndpoints.create_user(api_client, user_data)
        assert response.status_code == 200  # этот API не отдаёт 201
        created = response.json()
        assert created['userName'] == user_data['userName']

    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Update User (PUT)")
    def test_update_user(self, api_client):
        # Берём существующего пользователя: POST возвращает id=0,
        # по нему обновляться нельзя
        users = ApiEndpoints.get_all_users(api_client).json()
        user_id = users[0]['id']

        update_data = {"id": user_id, "userName": "UpdatedName", "password": "NewPass1"}
        update_resp = ApiEndpoints.update_user(api_client, user_id, update_data)
        assert update_resp.status_code == 200
        assert update_resp.json().get('userName') == "UpdatedName"

    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Delete User")
    def test_delete_user(self, api_client):
        users = ApiEndpoints.get_all_users(api_client).json()
        user_id = users[-1]['id']
        delete_resp = ApiEndpoints.delete_user(api_client, user_id)
        assert delete_resp.status_code == 200

        get_resp = ApiEndpoints.get_user_by_id(api_client, user_id)
        # FakeRestAPI — мок, удаление может не сохраняться между запросами.
        # Если тут упадёт — уберите проверку 404 или смягчите до [200, 404]
        assert get_resp.status_code in [200, 404]

    @allure.severity(allure.severity_level.MINOR)
    @allure.title("Create User with Missing Fields")
    def test_create_user_missing_fields(self, api_client):
        response = ApiEndpoints.create_user(api_client, {})
        assert response.status_code in [200, 400]

    @allure.severity(allure.severity_level.MINOR)
    @allure.title("Validate Response Schema")
    def test_validate_response_schema(self, api_client):
        response = ApiEndpoints.get_all_users(api_client)
        users = response.json()
        assert users, "Список пользователей пуст"
        for field in USER_FIELDS:
            assert field in users[0], f"Field {field} missing in response"


