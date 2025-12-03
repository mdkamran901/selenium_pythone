from selenium import webdriver
import config

class DriverFactory:

    @staticmethod
    def get_driver():
        if config.BROWSER.lower() == "chrome":
            driver = webdriver.Chrome()
        else:
            raise Exception("Unsupported browser!")

        driver.maximize_window()
        driver.implicitly_wait(config.WAIT)
        return driver
