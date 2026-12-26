import re

from playwright.sync_api import Locator, Page, expect


class InventoryPage:
    """Page Object for the SauceDemo product inventory catalog."""

    URL_PATTERN = re.compile(r".*/inventory\.html$")

    def __init__(self, page: Page) -> None:
        self.page = page
        self.page_title: Locator = page.locator('[data-test="title"]')
        self.inventory_list: Locator = page.locator('[data-test="inventory-list"]')
        self.cart_link: Locator = page.locator('[data-test="shopping-cart-link"]')
        self.cart_badge: Locator = page.locator('[data-test="shopping-cart-badge"]')

    def wait_until_loaded(self) -> None:
        """Wait until the inventory catalog is visible and ready."""
        expect(self.page).to_have_url(self.URL_PATTERN)
        expect(self.inventory_list).to_be_visible()

    def add_product_to_cart(self, product_slug: str) -> None:
        """Click the 'Add to cart' button for a product identified by its data-test slug."""
        add_button = self.page.locator(f'[data-test="add-to-cart-{product_slug}"]')
        add_button.click()

    def remove_product_from_cart(self, product_slug: str) -> None:
        """Click the 'Remove' button for a product identified by its data-test slug."""
        remove_button = self.page.locator(f'[data-test="remove-{product_slug}"]')
        remove_button.click()

    def get_cart_count(self) -> int:
        """Return the numeric badge count on the cart icon (0 when badge is hidden)."""
        if self.cart_badge.is_visible():
            return int(self.cart_badge.inner_text())
        return 0

    def go_to_cart(self) -> None:
        """Navigate to the shopping cart page."""
        self.cart_link.click()
