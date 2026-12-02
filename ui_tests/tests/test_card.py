import re

import allure
from allure import severity_level
from faker import Faker
from playwright.sync_api import expect

from config import Config
from ui_tests.pages.login_page import LoginPage
from ui_tests.pages.shop_page import ShopPage

fake = Faker()

VALID_CREDENTIALS = {"username": "standard_user", "password": "secret_sauce"}
LOCKED_CREDENTIALS = {"username": "locked_out_user", "password": "secret_sauce"}
INVALID_USERNAME = "wrong_user"
INVALID_PASSWORD = "wrong_password"

EXPECTED_ERROR_MSG = "Epic sadface: Username and password do not match any user in this service"
EXPECTED_ERROR_MSG_EMPTY = "Epic sadface: Username is required"


@allure.feature("UI Automation")
class TestSauceDemoUI:

    @allure.severity(severity_level.BLOCKER)
    @allure.title("Успешная авторизация с корректными учётными данными")
    @allure.description(
        "Проверяется успешный вход со стандартными учётными данными: "
        "URL страницы инвентаря и наличие логотипа приложения."
    )
    def test_login_success(self, login_page: LoginPage, shop_page: ShopPage):
        login_page.navigate_to(Config.UI_BASE_URL)
        login_page.login(VALID_CREDENTIALS["username"], VALID_CREDENTIALS["password"])

        expect(shop_page.page).to_have_url(re.compile(r".*inventory\.html"))
        assert login_page.is_element_present(".app_logo")

    @allure.severity(severity_level.BLOCKER)
    @allure.title("Неуспешная авторизация при неверных учётных данных")
    def test_login_invalid_password(self, login_page: LoginPage):
        login_page.navigate_to(Config.UI_BASE_URL)
        login_page.login(INVALID_USERNAME, INVALID_PASSWORD)

        assert EXPECTED_ERROR_MSG in login_page.get_error_message()

    @allure.severity(severity_level.CRITICAL)
    @allure.title("Вход заблокированного пользователя")
    def test_login_locked_user(self, login_page: LoginPage):
        login_page.navigate_to(Config.UI_BASE_URL)
        login_page.login(LOCKED_CREDENTIALS["username"], LOCKED_CREDENTIALS["password"])

        assert "Sorry, this user has been locked out." in login_page.get_error_message()

    @allure.severity(severity_level.CRITICAL)
    @allure.title("Проверка обработки пустых полей при входе")
    @allure.description(
        "Проверяется реакция системы на попытку входа без ввода логина и пароля. "
        "Ожидается сообщение о том, что поле имени пользователя обязательно."
    )
    def test_login_empty_fields(self, login_page: LoginPage):
        login_page.navigate_to(Config.UI_BASE_URL)
        login_page.click_login()

        assert EXPECTED_ERROR_MSG_EMPTY in login_page.get_error_message()

    @allure.severity(severity_level.NORMAL)
    @allure.title("Добавление товара в корзину")
    def test_add_item_to_cart(self, login_page: LoginPage, shop_page: ShopPage):
        login_page.navigate_to(Config.UI_BASE_URL)
        login_page.login(VALID_CREDENTIALS["username"], VALID_CREDENTIALS["password"])

        shop_page.add_first_item_to_cart()
        badge = shop_page.page.locator(".shopping_cart_badge")
        expect(badge).to_be_visible()
        expect(badge).to_have_text("1")

    @allure.severity(severity_level.NORMAL)
    @allure.title("Удаление товара из корзины")
    def test_remove_item_from_cart(self, login_page: LoginPage, shop_page: ShopPage):
        login_page.navigate_to(Config.UI_BASE_URL)
        login_page.login(VALID_CREDENTIALS["username"], VALID_CREDENTIALS["password"])

        shop_page.add_first_item_to_cart()
        shop_page.open_cart()

        shop_page.page.locator("[data-test^='remove-']").first.click()
        expect(shop_page.page.locator(".inventory_item_name")).to_have_count(0)

    @allure.severity(severity_level.MINOR)
    @allure.title("Корзина пуста перед покупками")
    def test_empty_cart_initially(self, login_page: LoginPage, shop_page: ShopPage):
        login_page.navigate_to(Config.UI_BASE_URL)
        login_page.login(VALID_CREDENTIALS["username"], VALID_CREDENTIALS["password"])

        shop_page.open_cart()
        expect(shop_page.page.locator(".inventory_item_name")).to_have_count(0)

    @allure.severity(severity_level.MINOR)
    @allure.title("Проверка списка товаров")
    def test_verify_product_titles(self, login_page: LoginPage, shop_page: ShopPage):
        login_page.navigate_to(Config.UI_BASE_URL)
        login_page.login(VALID_CREDENTIALS["username"], VALID_CREDENTIALS["password"])

        titles = shop_page.page.locator(".inventory_item_name").all_inner_texts()
        assert len(titles) == 6, "Should be 6 products"
        assert "Sauce Labs Backpack" in titles

    @allure.severity(severity_level.CRITICAL)
    @allure.title("Полный цикл оформления заказа")
    def test_full_checkout(self, login_page: LoginPage, shop_page: ShopPage):
        login_page.navigate_to(Config.UI_BASE_URL)
        login_page.login(VALID_CREDENTIALS["username"], VALID_CREDENTIALS["password"])

        shop_page.add_first_item_to_cart()
        shop_page.open_cart()
        shop_page.start_checkout()
        shop_page.fill_checkout_form(fake.first_name(), fake.last_name(), fake.postcode())
        shop_page.finish_order()
        shop_page.verify_success()

    @allure.severity(severity_level.NORMAL)
    @allure.title("Оформление заказа с почтовым индексом")
    def test_checkout_with_zip(self, login_page: LoginPage, shop_page: ShopPage):
        login_page.navigate_to(Config.UI_BASE_URL)
        login_page.login(VALID_CREDENTIALS["username"], VALID_CREDENTIALS["password"])

        shop_page.add_first_item_to_cart()
        shop_page.open_cart()
        shop_page.start_checkout()
        shop_page.fill_checkout_form(fake.first_name(), fake.last_name(), "12345")
        expect(shop_page.page).to_have_url(re.compile(r".*checkout-step-two\.html"))
        shop_page.finish_order()
        shop_page.verify_success()

    @allure.severity(severity_level.MINOR)
    @allure.title("Выход из системы")
    def test_logout(self, login_page: LoginPage, shop_page: ShopPage):
        login_page.navigate_to(Config.UI_BASE_URL)
        login_page.login(VALID_CREDENTIALS["username"], VALID_CREDENTIALS["password"])

        shop_page.page.click("#react-burger-menu-btn")
        shop_page.click("#logout_sidebar_link")

        expect(shop_page.page).to_have_url(re.compile(r"https://www\.saucedemo\.com/?$"))


