from utilities.logger import get_logger

class BasePage:
    logger = get_logger("BasePage")

    def __init__(self, page):
        self.page = page

    def click(self, locator):

        self.logger.info(f"Clicking element: {locator}")

        self.page.locator(locator).click()

    def enter_text(self, locator, text):

        self.logger.info(f"Entering text into: {locator}")

        self.page.locator(locator).fill(text)

    def get_text(self, locator):
        return self.page.locator(locator).inner_text()

    def is_visible(self, locator):
        return self.page.locator(locator).is_visible()

    def wait_for_element(self, locator):
        self.page.locator(locator).wait_for(state="visible")

    def navigate_to(self, url):

        self.logger.info(f"Navigating to: {url}")
    
        self.page.goto(url)