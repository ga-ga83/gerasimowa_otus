# глобальные фикстуры, скриншоты при ошибке
import pytest
import allure
import os

# фиксируем размер окна (по умолчанию у плагина 1280x720)
@pytest.fixture(scope="session")
def browser_context_args():
    return {"viewport": {"width": 1920, "height": 1080}}


# хук для скриншотов при падении
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        try:
            page = item.funcargs.get("page")
            if page:
                os.makedirs("allure-results", exist_ok=True)
                screenshot_path = f"allure-results/screenshot_{item.name}.png"
                page.screenshot(path=screenshot_path)
                with open(screenshot_path, "rb") as f:
                    allure.attach(
                        f.read(),
                        name=f"Screenshot on failure for {item.name}",
                        attachment_type=allure.attachment_type.PNG,
                    )
        except Exception as e:
            print(f"Failed to capture screenshot: {e}")


