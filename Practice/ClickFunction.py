from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://dd-demo-tau.vercel.app/web_elements.html#5-radio")
driver.maximize_window()
driver.implicitly_wait(20)
driver.find_element(By.ID, "maleRadio").click()
print("Radio Button clicked", "Test Passed")