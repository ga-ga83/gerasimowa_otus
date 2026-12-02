from ui_tests.pages.base_page import BasePage
from config import Config
import allure


class LoginPage(BasePage):

    USERNAME_FIELD = "#user-name"
    PASSWORD_FIELD = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MSG = ".error-message-container"

    @allure.step("Открыть страницу логина")
    def open(self):
        self.page.goto(Config.UI_BASE_URL)

    def login(self, username: str, password: str):
        with allure.step(f"Login as user: {username}"):
            self.enter_username(username)
            self.enter_password(password)
            self.click_login()

    @allure.step("Ввести имя пользователя")
    def enter_username(self, username: str):
        self.fill(self.USERNAME_FIELD, username)

    @allure.step("Ввести пароль")
    def enter_password(self, password: str):
        self.fill(self.PASSWORD_FIELD, password)

    def get_error_message(self):
        if self.is_element_present(self.ERROR_MSG):
            return self.get_text(self.ERROR_MSG)
        return None

    def click_login(self):
        with allure.step("Нажать Login"):
            self.click(self.LOGIN_BUTTON)


