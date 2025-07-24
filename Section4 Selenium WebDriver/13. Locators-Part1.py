import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

driver=webdriver.Chrome()
driver.get('https://demo.nopcommerce.com/')
driver.maximize_window()

# driver.find_element(By.ID, 'Email').clear()
# driver.find_element(By.ID, 'username').send_keys('gayatri.potadar+1681765486@nue.io')
# driver.find_element(By.NAME, 'Password').clear()
# driver.find_element(By.NAME, 'pw').send_keys('a@6odvUqsrias')
# driver.find_element(By.NAME, 'Login').click()
# Link Text
driver.find_element(By.LINK_TEXT, 'Register').click()
# Partial Link Text
# driver.find_element(By.PARTIAL_LINK_TEXT, 'Reg').click()


time.sleep(3)
driver.close()
# close command will close one browser at time
# driver.quit()
# quit command will close all the browser