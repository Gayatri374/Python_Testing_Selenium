import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('https://demo.nopcommerce.com/register?returnUrl=%2F')
driver.implicitly_wait(10)
driver.maximize_window()

search=driver.find_element(By.XPATH,"//input[@id='small-searchterms']")
print(search.is_displayed())
print(search.is_enabled())

radio=driver.find_element(By.XPATH,"//input[@id='gender-female']")
radio.click()
print(radio.is_selected())
time.sleep(3)

