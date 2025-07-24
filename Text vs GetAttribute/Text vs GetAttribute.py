from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('https://admin-demo.nopcommerce.com/login')
driver.maximize_window()

texto=driver.find_element(By.XPATH,"//input[@id='Email']")
print('result of text:', texto.text) # printed nothing
print('result of get_attribute:', texto.get_attribute('value')) # admin@yourstore.com


linko=driver.find_element(By.XPATH,"(//button[normalize-space()='Log in'])[1]")
print('result of text:', linko.text)
print('result of get_attribute:', linko.get_attribute('value'))
print('result of get_attribute:', linko.get_attribute('type'))