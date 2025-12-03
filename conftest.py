import pytest
from pytest_html import extras


def pytest_html_report_title(report):
    report.title = "Automation Test Report"


def pytest_html_results_summary(prefix, summary, postfix):
    prefix.extend([
        "<p><b>Project Name:</b> Selenium Framework</p>",
        "<p><b>Tester:</b> Md Kamran </p>"
    ])


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    result = outcome.get_result()

    if result.when == "call" and result.failed:
        driver = item.funcargs.get("setup")  # your fixture
        if driver:

            # create extra list if missing (IMPORTANT fix)
            if not hasattr(result, "extra"):
                result.extra = []

            # take screenshot
            screenshot = driver.get_screenshot_as_base64()

            # add image to report
            result.extra.append(extras.image(screenshot, "Screenshot"))
