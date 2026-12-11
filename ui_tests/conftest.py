# фикстуры браузера
import pytest
from ui_tests.pages.login_page import LoginPage
from ui_tests.pages.shop_page import ShopPage


@pytest.fixture()
def login_page(page):
    return LoginPage(page)


@pytest.fixture()
def shop_page(page):
    return ShopPage(page)
