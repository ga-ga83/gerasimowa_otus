"""Базовый класс с общими методами"""
import re
import allure
from playwright.sync_api import Page, Locator, expect
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError


DEFAULT_TIMEOUT = 10_000  # миллисекунды


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.page.set_default_timeout(DEFAULT_TIMEOUT)

    def navigate_to(self, url: str):
        with allure.step(f"Navigate to {url}"):
            self.page.goto(url)

    def find_element(self, selector: str) -> Locator:
        """Локатор с автожиданием при вызове действий (click/fill и т. д.)."""
        return self.page.locator(selector)

    def find_elements(self, selector: str) -> list[Locator]:
        """Все подходящие элементы. Автоожидание сработает только на действиях."""
        return self.page.locator(selector).all()

    def click(self, selector: str) -> None:
        with allure.step(f"Click element: {selector}"):
            self.page.locator(selector).click()

    def fill(self, selector: str, value: str):
        with allure.step(f"Fill {selector} with '{value}'"):
            self.page.fill(selector, value)

    def wait_for_url(self, expected_url: str):
        with allure.step(f"Wait for URL: {expected_url}"):
            expect(self.page).to_have_url(re.compile(expected_url))

    def get_text(self, selector: str) -> str:
        return self.page.locator(selector).inner_text()

    def get_attribute(self, selector: str, attr: str) -> str | None:
        return self.page.locator(selector).get_attribute(attr)

    def is_element_present(self, selector: str, timeout: int = 5000) -> bool:
        """Проверка с ожиданием: элемент должен стать видимым за timeout."""
        try:
            self.page.locator(selector).wait_for(state="visible", timeout=timeout)
            return True
        except PlaywrightTimeoutError:
            return False

    def find_elements_no_wait(self, selector: str) -> list[Locator]:
        """Список элементов без ожидания: пусто, если элементов нет."""
        locator = self.page.locator(selector)
        try:
            locator.wait_for(state="attached", timeout=1_000)
        except PlaywrightTimeoutError:
            return []
        return locator.all()


