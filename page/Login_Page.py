from selenium.webdriver.common.by import By
from base.Base_Class import Base_Class
import config


class Login_Page(Base_Class):

    def __init__(self, driver):
        super().__init__(driver)

        # Locators
        self.username = (By.ID, "username")
        self.password = (By.ID, "password")
        self.login_button = (By.ID, "submit")

    def open_login_page(self):
        self.navigate(config.BASE_URL)

    # Page Actions
    def enter_username(self, user):
        self.driver.find_element(*self.username).send_keys(user)

    def enter_password(self, pwd):
        self.driver.find_element(*self.password).send_keys(pwd)

    def click_login(self):
        self.driver.find_element(*self.login_button).click()

    def login(self, user, pwd):
        self.enter_username(user)
        self.enter_password(pwd)
        self.click_login()
