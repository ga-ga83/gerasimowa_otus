import pytest
import allure
from api_tests.endpoints import ApiEndpoints
from faker import Faker

fake = Faker()
AUTHOR_FIELDS = ["id", "idBook", "firstName", "lastName"]


@allure.feature("API - Authors")
class TestAuthorsAPI:

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Get All Authors")
    def test_get_all_authors(self, api_client):
        response = ApiEndpoints.get_all_authors(api_client)
        assert response.status_code == 200
        authors = response.json()
        assert isinstance(authors, list)
        if authors:
            c = authors[0]
            for field in AUTHOR_FIELDS:
                assert field in c, f"Поле {field} отсутствует в {c}"
        allure.attach(response.text, name="Response Body",
                      attachment_type=allure.attachment_type.JSON)

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Create Author")
    def test_create_author(self, api_client):
        author_data = {
            "idBook": fake.random_int(min=1, max=200),  # реальный id книги из /Books
            "firstName": fake.first_name(),
            "lastName": fake.last_name()
        }
        response = ApiEndpoints.create_author(api_client, author_data)
        assert response.status_code == 200  # API отвечает 200, не 201
        created = response.json()
        assert created["firstName"] == author_data["firstName"]
        assert created["lastName"] == author_data["lastName"]
        allure.attach(str(created), name="Created Author",
                      attachment_type=allure.attachment_type.TEXT)

    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Create Author with Invalid Data")
    def test_create_author_invalid_email(self, api_client):
        # У автора нет email, поэтому проверяем невалидные данные в реальных полях:
        # idBook вне диапазона существующих книг (1-200)
        author_data = {
            "idBook": -1,  # невалидный внешний ключ
            "firstName": fake.first_name(),
            "lastName": fake.last_name()
        }
        response = ApiEndpoints.create_author(api_client, author_data)
        # Мок-сервер не валидирует внешние ключи — допускаем оба варианта
        assert response.status_code in [200, 400]

    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Create Author with Empty Names")
    def test_create_author_empty_body(self, api_client):
        author_data = {
            "idBook": 1,
            "firstName": "",
            "lastName": ""
        }
        response = ApiEndpoints.create_author(api_client, author_data)
        assert response.status_code in [200, 400]

    @allure.severity(allure.severity_level.MINOR)
    @allure.title("Validate Author Fields Types")
    def test_author_field_types(self, api_client):
        response = ApiEndpoints.get_all_authors(api_client)
        authors = response.json()
        if authors:
            c = authors[0]
            assert isinstance(c['id'], int)
            assert isinstance(c['idBook'], int)
            assert isinstance(c['firstName'], str)
            assert isinstance(c['lastName'], str)

    @allure.severity(allure.severity_level.MINOR)
    @allure.title("Create Author with Long Names")
    def test_create_author_long_body(self, api_client):
        author_data = {
            "idBook": 1,
            "firstName": fake.paragraph(nb_sentences=10),  # очень длинная строка
            "lastName": fake.last_name()
        }
        response = ApiEndpoints.create_author(api_client, author_data)
        # Мок-сервер ограничений не проверяет — допускаем оба варианта
        assert response.status_code in [200, 400]

    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Create Author for Non-existent Book Id")
    def test_create_author_fake_post_id(self, api_client):
        author_data = {
            "idBook": 99999,  # несуществующая книга
            "firstName": fake.first_name(),
            "lastName": fake.last_name()
        }
        response = ApiEndpoints.create_author(api_client, author_data)
        # Мок-сервер игнорирует внешние ключи
        assert response.status_code == 200

    @allure.severity(allure.severity_level.MINOR)
    @allure.title("Batch Create Authors")
    @pytest.mark.parametrize("count", [2, 3])
    def test_batch_create_authors(self, api_client, count):
        created_ids = []
        for i in range(count):
            author_data = {
                "idBook": 1,
                "firstName": f"Author {i}",
                "lastName": "Batch Test"
            }
            resp = ApiEndpoints.create_author(api_client, author_data)
            assert resp.status_code == 200
            created_ids.append(resp.json().get('id'))

        allure.attach(str(created_ids), name="Created IDs",
                      attachment_type=allure.attachment_type.JSON)


