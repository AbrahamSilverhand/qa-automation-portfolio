from playwright.sync_api import Locator, Page


class LoginPage:
    """Page Object for the SauceDemo authentication screen."""

    URL = "https://www.saucedemo.com/"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.username_input: Locator = page.locator('[data-test="username"]')
        self.password_input: Locator = page.locator('[data-test="password"]')
        self.login_button: Locator = page.locator('[data-test="login-button"]')
        self.error_banner: Locator = page.locator('[data-test="error"]')

    def navigate(self) -> None:
        """Open the SauceDemo login page."""
        self.page.goto(self.URL, wait_until="domcontentloaded")

    def login(self, username: str, password: str) -> None:
        """Fill credentials and submit the login form."""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def get_error_message(self) -> str:
        """Return the visible login error message text."""
        self.error_banner.wait_for(state="visible")
        return self.error_banner.inner_text()
