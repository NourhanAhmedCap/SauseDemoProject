from playwright.sync_api import Page
from pages.BasePage import BasePage


class LoginPage(BasePage):
    # -------- locators --------
    USERNAME_INPUT = "#user-name"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MESSAGE = ".error-message-container.error"

    def __init__(self, page: Page):
        super().__init__(page)

    def open(self, base_url: str):
        self.goto(base_url)

    def login(self, username: str, password: str):
        self.page.fill(self.USERNAME_INPUT, username)
        self.page.fill(self.PASSWORD_INPUT, password)
        self.page.click(self.LOGIN_BUTTON)

    def get_error(self):
        return self.page.text_content(self.ERROR_MESSAGE)
