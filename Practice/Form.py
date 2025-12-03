# importing the modules
from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep

# using chrome driver
driver = webdriver.Chrome()
driver.maximize_window()
# web page url
driver.get("https://docs.oracle.com/javase/8/docs/api/")

# click on 1st frame
# switch to 1st frame
driver.switch_to.frame("packageListFrame")

sleep(4)
element= driver.find_element(By.XPATH,"//a[normalize-space()='java.applet']")
element.click()
driver.switch_to.default_content()

driver.switch_to.frame("packageFrame")
sleep(5)
element= driver.find_element(By.XPATH,"//a[normalize-space()='Applet']")
element.click()
driver.switch_to.default_content()
driver.switch_to.frame("classFrame")
sleep(5)
sleep(5)
element= driver.find_element(By.XPATH,"//a[@href='../../java/lang/Object.html'][1]")
element.click()

# back to default web page frame
#driver.switch_to.default_content()
sleep(5)
print(driver.current_url,"Test Paased")