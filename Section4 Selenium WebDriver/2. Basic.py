from selenium import webdriver
import time

from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get('https://admin-demo.nopcommerce.com/login')

driver.maximize_window()
print(driver.title)

driver.find_element(By.NAME, 'Email').clear()
driver.find_element(By.NAME, 'Email').send_keys('admin@yourstore.com')
driver.find_element(By.ID, 'Password').clear()
driver.find_element(By.ID, 'Password').send_keys('admin')
time.sleep(3)
driver.close()