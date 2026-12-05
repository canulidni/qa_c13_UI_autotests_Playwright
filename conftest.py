import os
from pathlib import Path

import pytest
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://qa-scooter.praktikum-services.ru")
# В Chrome учебный сайт не показывает окно «Заказ оформлен»
# после подтверждения заказа, поэтому по умолчанию используем Firefox.
BROWSER = os.getenv("BROWSER", "firefox")
SCREENSHOTS_DIR = Path("screenshots")


@pytest.fixture(scope="session")
def browser():
    """Запускает браузер один раз на весь прогон."""
    with sync_playwright() as playwright:
        browser = getattr(playwright, BROWSER).launch(headless=True)
        yield browser
        browser.close()


@pytest.fixture
def page(browser, request):
    """Даёт каждому тесту чистую страницу и сохраняет скриншот при падении."""
    context = browser.new_context(
        base_url=BASE_URL,
        viewport={"width": 1280, "height": 720},
    )
    page = context.new_page()

    yield page

    rep_call = getattr(request.node, "rep_call", None)
    if rep_call is not None and rep_call.failed:
        SCREENSHOTS_DIR.mkdir(exist_ok=True)
        page.screenshot(
            path=str(SCREENSHOTS_DIR / f"{request.node.name}.png"),
            full_page=True,
        )

    page.close()
    context.close()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)