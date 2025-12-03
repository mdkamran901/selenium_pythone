import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.implicitly_wait(2)
driver.get("https://dd-demo-tau.vercel.app/web_elements.html#7-dropdown")
Select(driver.find_element(By.ID, "dropdownField")).select_by_index(2)
time.sleep(2)