import sys
from pathlib import Path

import pytest
from playwright.sync_api import Page

# Ensure e2e-playwright/ is importable regardless of the working directory
PROJECT_DIR = Path(__file__).resolve().parent
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

from pages.cart_checkout_page import CartCheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

BASE_URL = "https://www.saucedemo.com/"


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args: dict) -> dict:
    """Configure shared browser context defaults for E2E execution."""
    return {
        **browser_context_args,
        "viewport": {"width": 1280, "height": 720},
        "base_url": BASE_URL,
    }


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    """Return a LoginPage instance navigated to SauceDemo."""
    lp = LoginPage(page)
    lp.navigate()
    return lp


@pytest.fixture
def inventory_page(page: Page) -> InventoryPage:
    """Return an InventoryPage instance."""
    return InventoryPage(page)


@pytest.fixture
def cart_checkout_page(page: Page) -> CartCheckoutPage:
    """Return a CartCheckoutPage instance."""
    return CartCheckoutPage(page)


@pytest.fixture
def authenticated_inventory_page(
    login_page: LoginPage,
    inventory_page: InventoryPage,
) -> InventoryPage:
    """Log in as standard_user and return the ready InventoryPage."""
    login_page.login("standard_user", "secret_sauce")
    inventory_page.wait_until_loaded()
    return inventory_page
