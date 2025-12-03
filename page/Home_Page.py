from selenium.webdriver.common.by import By

import config
from base.Base_Class import Base_Class


class  Home_Page(Base_Class):
    def __init__(self, driver):
        super().__init__(driver)

        # Locators
        self.home = (By.XPATH, "//a[normalize-space()='Home']")

        # Page Actions
    def click_home(self):
        self.driver.find_element(self.home).click()

    def open_click_home(self):
        self.navigate(config.BASE_URL)
