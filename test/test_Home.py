import pytest
from page.Home_Page import Home_Page
from utility.driver_factory import DriverFactory

@pytest.fixture()
def setup():
    driver = DriverFactory.get_driver()
    yield driver
    driver.quit()

def test_home_click(setup):
    home_page = Home_Page(setup)
    home_page.open_click_home()  # Navigate to base URL
    home_page.click_home()    # Click the Home link

