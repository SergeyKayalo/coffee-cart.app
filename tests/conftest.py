import logging
from pathlib import Path
import allure
import pytest
from playwright.sync_api import Page

from pages.cart_page import CartPage
from pages.menu_page import MenuPage

logger = logging.getLogger(__name__)
SCREENSHOTS_DIR = Path(__file__).resolve().parent.parent / "log" / "screenshots"

# Для экранирования request.node.nodeid (<путь от rootdir>::<имя теста>[<id параметров>])
def _safe_name(value: str) -> str:
    return (
        value.replace("/", "_")
        .replace("\\", "_")
        .replace("::", "_")
        .replace("[", "_")
        .replace("]", "")
    )


# Хук pytest для создания параметра отключения скриншотов
def pytest_addoption(parser):
    parser.addoption(
        "--no-screenshot",
        action="store_true",
        default=False,
        dest="no_screenshot",
        help="Не делать скриншоты при падении и в негативных сценариях",
    )

# Вызов встроенного в pytest хука для записи информации о запускаемом тесте
# Пример выполнения:
# 2026-12-10 17:16:18 - conftest - INFO - === Старт теста:
# tests/test_menu.py::test_same_product_added_twice[chromium] ===
def pytest_runtest_logstart(nodeid, location):
    logger.info("=== Старт теста: %s ===", nodeid)


@pytest.fixture
def menu_page(page: Page):
    return MenuPage(page)


@pytest.fixture
def cart_page(page: Page):
    return CartPage(page)


# скриншот-доказательство для зелёных негативных тестов.
@pytest.fixture
def attach_screenshot(page: Page, request):
    def _attach(name: str):
        if request.config.getoption("no_screenshot"):
            return None
        SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
        screenshot = SCREENSHOTS_DIR / f"{_safe_name(request.node.nodeid)}.png"
        page.screenshot(path=str(screenshot), full_page=True)
        allure.attach.file(
            str(screenshot),
            name=name,
            attachment_type=allure.attachment_type.PNG,
        )
        logger.info("Скриншот-подтверждение: %s", screenshot)
        return screenshot

    return _attach


# Скриншот для упавших тестов
@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        screenshot = None
        no_screenshot = item.config.getoption("no_screenshot")

        if page is not None and not page.is_closed() and not no_screenshot:
            SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
            screenshot = SCREENSHOTS_DIR / f"{_safe_name(item.nodeid)}.png"
            try:
                page.screenshot(path=str(screenshot), full_page=True)
                allure.attach.file(
                    str(screenshot),
                    name="Скриншот при падении",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception as exc:
                screenshot = None
                logger.error("Не удалось сделать скриншот %s: %s", item.nodeid, exc)

        logger.error(
            "Тест не прошёл: %s\n%s%s",
            item.nodeid,
            report.longreprtext,
            f"\nСкриншот: {screenshot}" if screenshot else "",
        )
    return report
