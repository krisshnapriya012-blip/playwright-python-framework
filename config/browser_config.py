
from playwright.sync_api import sync_playwright

from config.config import Config


class BrowserConfig:

    def __init__(self):
        self.playwright = None
        self.browser = None

    def launch_browser(self):

        self.playwright = sync_playwright().start()

        if Config.BROWSER == "chromium":
            self.browser = self.playwright.chromium.launch(
                headless=Config.HEADLESS
            )

        elif Config.BROWSER == "firefox":
            self.browser = self.playwright.firefox.launch(
                headless=Config.HEADLESS
            )

        elif Config.BROWSER == "webkit":
            self.browser = self.playwright.webkit.launch(
                headless=Config.HEADLESS
            )

        else:
            raise ValueError("Unsupported browser")

        return self.browser

    def close_browser(self):

        if self.browser:
            self.browser.close()

        if self.playwright:
            self.playwright.stop()
