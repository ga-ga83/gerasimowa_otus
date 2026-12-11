import allure
from allure import severity_level

from ui_tests.pages.login_page import LoginPage

VALID_CREDENTIALS = {"username": "standard_user", "password": "secret_sauce"}
INVALID_USERNAME = "wrong_user"
INVALID_PASSWORD = "wrong_password"

EXPECTED_ERROR_MSG = ("Epic sadface: Username and password "
                      "do not match any user in this service")
EXPECTED_ERROR_MSG_EMPTY = "Epic sadface: Username is required"


@allure.feature("Авторизация пользователя")
class TestLogin:

    @allure.severity(severity_level.BLOCKER)
    @allure.title("Успешная авторизация с корректными учётными данными")
    @allure.description(
        "Проверяется успешный вход со стандартными учётными данными: "
        "URL страницы инвентаря и наличие логотипа приложения."
    )
    def test_successful_login(self, login_page: LoginPage):
        login_page.navigate_to("https://www.saucedemo.com/")
        login_page.login(VALID_CREDENTIALS["username"],
                         VALID_CREDENTIALS["password"])

        with allure.step("Проверить, что пользователь на странице инвентаря"):
            assert "/inventory.html" in login_page.page.url
            assert login_page.is_element_present(".app_logo")

    @allure.severity(severity_level.CRITICAL)
    @allure.title("Неуспешная авторизация при неверных учётных данных")
    @allure.story("Обработка неверных учётных данных")
    def test_unsuccessful_login_wrong_credentials(self, login_page: LoginPage):
        login_page.navigate_to("https://www.saucedemo.com/")
        login_page.login(INVALID_USERNAME, INVALID_PASSWORD)

        assert EXPECTED_ERROR_MSG in login_page.get_error_message()

    @allure.severity(severity_level.CRITICAL)
    @allure.title("Проверка обработки пустых полей при входе")
    @allure.story("Валидация обязательных полей")
    def test_unsuccessful_login_empty_fields(self, login_page: LoginPage):
        login_page.navigate_to("https://www.saucedemo.com/")
        login_page.click_login()

        assert EXPECTED_ERROR_MSG_EMPTY in login_page.get_error_message()
