from allure import step as allure_step
from ui_tests.pages.base_page import BasePage


class ShopPage(BasePage):
    # каталог
    ADD_TO_CART_BUTTONS = "[data-test^='add-to-cart-']"
    REMOVE_BUTTONS = "[data-test^='remove-']"
    ITEM_TITLES = ".inventory_item_name"
    CART_ICON = ".shopping_cart_link"
    CART_BADGE = ".shopping_cart_badge"

    # корзина и checkout
    CHECKOUT_BUTTON = "[data-test='checkout']"
    CONTINUE_BUTTON = "[data-test='continue']"
    FINISH_BUTTON = "[data-test='finish']"
    FIRST_NAME_INPUT = "[data-test='firstName']"
    LAST_NAME_INPUT = "[data-test='lastName']"
    POSTAL_CODE_INPUT = "[data-test='postalCode']"

    # страница успешного заказа
    SUCCESS_HEADER = ".complete-header"
    SUCCESS_MESSAGE = ".complete-text"
    BACK_TO_PRODUCTS_BUTTON = "[data-test='back-to-products']"

    MAX_CART_ITEMS = 10  # страховка для clear_cart

    def add_first_item_to_cart(self):
        with allure_step("Добавить первый товар в корзину"):
            self.page.locator(self.ADD_TO_CART_BUTTONS).first.click()

    def add_item_to_cart(self, index: int = 0):
        with allure_step(f"Добавить товар с индексом {index} в корзину"):
            self.page.locator(self.ADD_TO_CART_BUTTONS).nth(index).click()

    def remove_item_from_cart(self, index: int = 0):
        with allure_step(f"Удалить товар с индексом {index} из корзины"):
            self.page.locator(self.REMOVE_BUTTONS).nth(index).click()

    def open_cart(self):
        with allure_step("Открыть корзину"):
            self.click(self.CART_ICON)

    def get_cart_count(self) -> int:
        badge = self.page.locator(self.CART_BADGE)
        if badge.count() == 0:
            return 0
        return int(badge.inner_text())

    # псевдоним для совместимости
    get_cart_badge_count = get_cart_count

    def start_checkout(self):
        with allure_step("Начать оформление заказа"):
            self.click(self.CHECKOUT_BUTTON)

    def fill_checkout_form(self, first_name: str, last_name: str, postal_code: str):
        with allure_step("Заполнить форму оформления заказа"):
            self.page.locator(self.FIRST_NAME_INPUT).fill(first_name)
            self.page.locator(self.LAST_NAME_INPUT).fill(last_name)
            self.page.locator(self.POSTAL_CODE_INPUT).fill(postal_code)
            self.click(self.CONTINUE_BUTTON)

    def finish_order(self):
        with allure_step("Завершить заказ"):
            self.click(self.FINISH_BUTTON)

    def get_success_message_text(self) -> str:
        return self.get_text(self.SUCCESS_HEADER)

    def is_success_message_present(self) -> bool:
        return self.page.locator(self.SUCCESS_MESSAGE).count() > 0

    def verify_success(self):
        text = self.get_success_message_text()
        if "Thank you" not in text:
            raise AssertionError(f"Expected success message, got: {text}")

    def go_back_to_products(self):
        with allure_step("Вернуться к списку товаров"):
            self.click(self.BACK_TO_PRODUCTS_BUTTON)

    def clear_cart(self):
        with allure_step("Очистить корзину"):
            for _ in range(self.MAX_CART_ITEMS):
                buttons = self.page.locator(self.REMOVE_BUTTONS)
                if buttons.count() == 0:
                    return
                buttons.first.click()
            raise AssertionError("Корзина не опустела — возможно, "
                                 "локатор Remove матчит лишнее")

    def get_item_titles(self) -> list[str]:
        return self.page.locator(self.ITEM_TITLES).all_inner_texts()
