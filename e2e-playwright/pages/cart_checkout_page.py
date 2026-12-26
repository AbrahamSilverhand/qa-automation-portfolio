import re

from playwright.sync_api import Locator, Page, expect


class CartCheckoutPage:
    """Page Object covering the Cart, Checkout Information, Overview, and Confirmation screens."""

    CART_URL_PATTERN = re.compile(r".*/cart\.html$")
    CHECKOUT_STEP_ONE_URL = re.compile(r".*/checkout-step-one\.html$")
    CHECKOUT_STEP_TWO_URL = re.compile(r".*/checkout-step-two\.html$")
    CHECKOUT_COMPLETE_URL = re.compile(r".*/checkout-complete\.html$")

    def __init__(self, page: Page) -> None:
        self.page = page
        # Cart screen
        self.cart_items: Locator = page.locator('[data-test="inventory-item"]')
        self.checkout_button: Locator = page.locator('[data-test="checkout"]')

        # Checkout Step One (Customer Information)
        self.first_name_input: Locator = page.locator('[data-test="firstName"]')
        self.last_name_input: Locator = page.locator('[data-test="lastName"]')
        self.postal_code_input: Locator = page.locator('[data-test="postalCode"]')
        self.continue_button: Locator = page.locator('[data-test="continue"]')

        # Checkout Step Two (Order Overview)
        self.summary_total: Locator = page.locator('[data-test="total-label"]')
        self.finish_button: Locator = page.locator('[data-test="finish"]')

        # Checkout Complete (Confirmation)
        self.complete_header: Locator = page.locator('[data-test="complete-header"]')
        self.complete_text: Locator = page.locator('[data-test="complete-text"]')

    def proceed_to_checkout(self) -> None:
        """Verify cart view and advance to Checkout Step One."""
        expect(self.page).to_have_url(self.CART_URL_PATTERN)
        self.checkout_button.click()
        expect(self.page).to_have_url(self.CHECKOUT_STEP_ONE_URL)

    def fill_customer_information(
        self,
        first_name: str,
        last_name: str,
        postal_code: str,
    ) -> None:
        """Complete shipping details and proceed to Order Overview."""
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        self.continue_button.click()
        expect(self.page).to_have_url(self.CHECKOUT_STEP_TWO_URL)

    def finish_order(self) -> None:
        """Submit the order on the overview screen and wait for confirmation."""
        expect(self.summary_total).to_be_visible()
        self.finish_button.click()
        expect(self.page).to_have_url(self.CHECKOUT_COMPLETE_URL)

    def get_confirmation_header(self) -> str:
        """Return the order confirmation heading text."""
        expect(self.complete_header).to_be_visible()
        return self.complete_header.inner_text()
