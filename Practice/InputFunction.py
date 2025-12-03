from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By

driver= webdriver.Chrome()
driver.get("https://dd-demo-tau.vercel.app/web_elements.html")
driver.maximize_window()
sleep(3)
driver.find_element(By.ID, "textInputField").send_keys("Testing123")
sleep(3)
driver.find_element(By.ID, "passwordField").send_keys("test123")
sleep(3)
driver.find_element(By.ID, "emailField").send_keys("mdkamran901@gmail.com")
print("Test Passed")
