import time

import allure
import pytest
from allure_commons.types import AttachmentType

from webdriver.webdriver_factory import create_driver

@pytest.fixture(scope="function")
def setup_driver(request):
    driver = create_driver()
    driver.implicitly_wait(4)
    try:
        yield driver
    finally:
        report = getattr(request.node, "rep_call", None)
        if report is not None and report.failed:
            allure.attach(
                driver.get_screenshot_as_png(),
                name=f"Screenshot_{request.node.name}_{int(time.time())}",
                attachment_type=AttachmentType.PNG,
            )
        driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)