# importing the modules
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# using chrome driver
driver = webdriver.Chrome()
driver.maximize_window()
# web page url
driver.get("https://demo.automationtesting.in/Frames.html")

# switch to 1st frame
driver.switch_to.frame("singleframe")

# click on 1st frame
element= driver.find_element(By.XPATH,"//input[@type='text'][1]")
element.click()
element.send_keys("Testing")

# back to default web page frame
#driver.switch_to.default_content()


time.sleep(4)