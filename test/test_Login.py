import pytest

from page.Login_Page import Login_Page
from utility.driver_factory import DriverFactory



@pytest.fixture()
def setup():
    driver = DriverFactory.get_driver()
    yield driver
    driver.quit()


def test_valid_login(setup):
    login = Login_Page(setup)
    login.open_login_page()
    login.login("student", "Password123")

    #assert "Dashboard" in setup.page_source
