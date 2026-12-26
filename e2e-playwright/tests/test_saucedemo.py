from playwright.sync_api import expect

from pages.cart_checkout_page import CartCheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_successful_login_redirects_to_inventory(
    login_page: LoginPage,
    inventory_page: InventoryPage,
) -> None:
    """Verify that standard_user can authenticate and land on the inventory catalog."""
    login_page.login("standard_user", "secret_sauce")

    inventory_page.wait_until_loaded()
    expect(inventory_page.page_title).to_have_text("Products")


def test_invalid_login_shows_error_message(login_page: LoginPage) -> None:
    """Verify that invalid credentials trigger the expected authentication error banner."""
    login_page.login("invalid_user", "wrong_password")

    expect(login_page.error_banner).to_be_visible()
    expect(login_page.error_banner).to_contain_text(
        "Epic sadface: Username and password do not match any user in this service"
    )


def test_add_and_remove_products_updates_cart_counter(
    authenticated_inventory_page: InventoryPage,
) -> None:
    """Verify adding and removing products dynamically updates the cart badge counter."""
    backpack = "sauce-labs-backpack"
    bike_light = "sauce-labs-bike-light"

    authenticated_inventory_page.add_product_to_cart(backpack)
    expect(authenticated_inventory_page.cart_badge).to_have_text("1")

    authenticated_inventory_page.add_product_to_cart(bike_light)
    expect(authenticated_inventory_page.cart_badge).to_have_text("2")

    authenticated_inventory_page.remove_product_from_cart(backpack)
    expect(authenticated_inventory_page.cart_badge).to_have_text("1")

    authenticated_inventory_page.remove_product_from_cart(bike_light)
    expect(authenticated_inventory_page.cart_badge).to_be_hidden()
    assert authenticated_inventory_page.get_cart_count() == 0


def test_complete_e2e_checkout_flow(
    authenticated_inventory_page: InventoryPage,
    cart_checkout_page: CartCheckoutPage,
) -> None:
    """Verify an end-to-end purchase from product selection through order confirmation."""
    authenticated_inventory_page.add_product_to_cart("sauce-labs-backpack")
    expect(authenticated_inventory_page.cart_badge).to_have_text("1")

    authenticated_inventory_page.go_to_cart()
    expect(cart_checkout_page.cart_items).to_have_count(1)

    cart_checkout_page.proceed_to_checkout()
    cart_checkout_page.fill_customer_information(
        first_name="Laura",
        last_name="Mendez",
        postal_code="28001",
    )
    cart_checkout_page.finish_order()

    expect(cart_checkout_page.complete_header).to_have_text("Thank you for your order!")
    expect(cart_checkout_page.complete_text).to_be_visible()
