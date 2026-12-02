import pytest
import allure
from api_tests.endpoints import ApiEndpoints
from faker import Faker

fake = Faker()
BOOK_FIELDS = ["id", "title", "description", "pageCount", "excerpt", "publishDate"]


@allure.feature("API - Books")
class TestBooksAPI:

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Get All Books")
    def test_get_all_books(self, api_client):
        response = ApiEndpoints.get_all_books(api_client)
        assert response.status_code == 200
        books = response.json()
        assert isinstance(books, list)
        if books:
            for field in BOOK_FIELDS:
                assert field in books[0], f"Поле {field} отсутствует в ответе"
        allure.attach(str(len(books)), name="Books Count",
                      attachment_type=allure.attachment_type.TEXT)

    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("Create New Book")
    def test_create_books(self, api_client):
        books_data = {
            "title": fake.word().capitalize(),
            "pageCount": fake.random_int(min=10, max=1000),
            "description": fake.sentence()
        }
        response = ApiEndpoints.create_book(api_client, books_data)
        assert response.status_code == 200  # API отвечает 200, не 201
        created_book = response.json()
        assert created_book['title'] == books_data['title']
        assert created_book['pageCount'] == books_data['pageCount']

    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Create Multiple Books via Parametrization")
    @pytest.mark.parametrize("books_count", [1, 5, 10])
    def test_create_multiple_books_batch(self, api_client, books_count):
        created_ids = []
        for i in range(books_count):
            books_data = {
                "title": f"Book Test {i}",
                "pageCount": (i + 1) * 100,
                "description": f"Description for book {i}"
            }
            resp = ApiEndpoints.create_book(api_client, books_data)
            assert resp.status_code == 200
            created = resp.json()
            assert created['title'] == books_data['title']
            created_ids.append(created['id'])

        allure.attach(str(created_ids), name="Created IDs",
                      attachment_type=allure.attachment_type.JSON)


