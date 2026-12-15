from utilities.logger import get_logger
from pages.base_page import BasePage


class LoginPage(BasePage):
    logger = get_logger("LoginPage")
    USERNAME = "#user-name"
    PASSWORD = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MESSAGE = "[data-test='error']"

    def login(self, username, password):

        self.logger.info("Entering username")

        self.enter_text(self.USERNAME, username)

        self.logger.info("Entering password")

        self.enter_text(self.PASSWORD, password)

        self.logger.info("Clicking login button")

        self.click(self.LOGIN_BUTTON)

        self.logger.info("Login button clicked")

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)

    