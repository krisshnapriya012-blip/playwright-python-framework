import allure
import pytest
import time
from pathlib import Path
from datetime import datetime

from utilities.logger import get_logger
from config.browser_config import BrowserConfig
from config.config import Config
session_start_time = None

@pytest.fixture
def browser_page():

    browser_config = BrowserConfig()

    context = None

    try:
        browser = browser_config.launch_browser()

        context = browser.new_context()

        page = context.new_page()

        page.set_default_timeout(Config.DEFAULT_TIMEOUT)

        yield page

    finally:

        if context:
            context.close()

        browser_config.close_browser()

logger = get_logger("Pytest")

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):

    if call.when == "setup":
        item.start_time = time.time()

    outcome = yield
    report = outcome.get_result()

    if report.when == "call":

        duration = time.time() - item.start_time

        logger.info(
            f"TEST DURATION: {item.name} - {duration:.2f} seconds"
        )

        if report.passed:
            logger.info(f"TEST PASSED: {item.name}")

        elif report.failed:
            logger.error(f"TEST FAILED: {item.name}")

            page = item.funcargs.get("browser_page")

            if page:
                Path("screenshots").mkdir(exist_ok=True)
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

                screenshot_path = (
                    Path("screenshots") / f"{item.name}_{timestamp}.png"
                )

                try:
                    page.screenshot(path=str(screenshot_path))
                    logger.info(f"Screenshot saved: {screenshot_path}")
                    allure.attach.file(
                        str(screenshot_path),
                        name="Failure Screenshot",
                        attachment_type=allure.attachment_type.PNG
                   )
                except Exception as e:
                    logger.error(f"Failed to capture screenshot: {e}")

        elif report.skipped:
            logger.warning(f"TEST SKIPPED: {item.name}")
def pytest_sessionstart(session):
    global session_start_time
    session_start_time = time.time()

def pytest_terminal_summary(terminalreporter, exitstatus, config):
    total_duration = time.time() - session_start_time
    passed = len(terminalreporter.stats.get("passed", []))
    failed = len(terminalreporter.stats.get("failed", []))
    skipped = len(terminalreporter.stats.get("skipped", []))

    total = passed + failed + skipped

    logger.info("========== TEST EXECUTION SUMMARY ==========")
    logger.info(f"Total Tests: {total}")
    logger.info(f"Passed Tests: {passed}")
    logger.info(f"Failed Tests: {failed}")
    logger.info(f"Skipped Tests: {skipped}")
    logger.info(f"Total Execution Time: {total_duration:.2f} seconds")
    logger.info("============================================")