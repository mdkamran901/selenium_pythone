class Base_Class:

    def __init__(self, driver):
        self.driver = driver

    def navigate(self, url):
        self.driver.get(url)
