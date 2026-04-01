import pytest
from playwright.sync_api import sync_playwright
from utils.config import Config
from utils.logger import get_logger
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

logger = get_logger()

@pytest.fixture(scope="function")
def browser_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=Config.HEADLESS)
        context = browser.new_context()
        page = context.new_page()
        yield page
        browser.close()

@pytest.mark.flaky(reruns=2)
def test_e2e_flow(browser_page):
    page = browser_page
    page.goto(Config.BASE_URL)

    logger.info("Logging in")
    LoginPage(page).login(Config.USERNAME, Config.PASSWORD)

    logger.info("Adding item to cart")
    InventoryPage(page).add_to_cart()

    logger.info("Checkout process")
    CartPage(page).go_to_checkout()
    CheckoutPage(page).complete_checkout()

    logger.info("Logging out")
    page.click("#react-burger-menu-btn")
    page.click("#logout_sidebar_link")

    assert "saucedemo" in page.url