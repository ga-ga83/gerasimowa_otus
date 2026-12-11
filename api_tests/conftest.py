# фикстуры HTTP клиента
import pytest
import requests
from config import Config


@pytest.fixture
def api_client():
    client = requests.Session()
    client.base_url = Config.API_BASE_URL
    return client


def pytest_addoption(parser):
    parser.addoption("--api-base-url", action="store",
                     default=Config.API_BASE_URL)
