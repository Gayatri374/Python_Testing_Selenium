import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get('https://www.google.com/')
driver.maximize_window()

name=driver.find_element(By.NAME,'q')
name.send_keys('Selenium')
name.submit()

