import os
import shutil
import tempfile
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from config.config import USERS
from pages.login_page import LoginPage


@pytest.fixture
def driver():
    # SauceDemo persists cart/session state in the browser's local storage.
    # Without an explicit, unique profile per test, that state can leak
    # between tests (e.g. an earlier test's cart items showing up in a
    # later one). A fresh --user-data-dir per test guarantees isolation
    # regardless of what Chrome/Selenium version does by default.
    profile_dir = tempfile.mkdtemp(prefix="chrome-profile-")

    options = webdriver.ChromeOptions()
    if os.getenv("HEADLESS", "false").lower() == "true":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1400,900")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument(f"--user-data-dir={profile_dir}")

    service = Service(ChromeDriverManager().install())
    drv = webdriver.Chrome(service=service, options=options)

    yield drv

    drv.quit()
    shutil.rmtree(profile_dir, ignore_errors=True)


@pytest.fixture
def logged_in_driver(driver):
    """Returns a driver already logged in as the standard user, on the inventory page."""
    login_page = LoginPage(driver).load()

    # Belt-and-suspenders: explicitly clear any residual storage before logging
    # in, even though the profile directory is already fresh per test. This
    # guarantees an empty cart no matter what the browser/profile does.
    driver.execute_script("window.localStorage.clear(); window.sessionStorage.clear();")
    driver.refresh()

    login_page.login(USERS["standard"]["username"], USERS["standard"]["password"])
    return driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach a screenshot to the HTML report whenever a test fails."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver") or item.funcargs.get("logged_in_driver")
        if driver is not None:
            os.makedirs("screenshots", exist_ok=True)
            screenshot_path = os.path.join("screenshots", f"{item.name}.png")
            driver.save_screenshot(screenshot_path)

            if "pytest_html" in item.config.pluginmanager.list_plugin_distinfo().__str__():
                pass  # pytest-html picks this up via extra below if configured

            extra = getattr(report, "extra", [])
            try:
                import pytest_html
                extra.append(pytest_html.extras.image(screenshot_path))
                report.extra = extra
            except ImportError:
                pass
