# Interview question
# How you find multiple elements
# what locators you use - Class name or tag name


import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('https://demo.nopcommerce.com/')
driver.maximize_window()

# find_elements for class name

# sliders=driver.find_elements(By.CLASS_NAME, 'classname')
# print(len(sliders))

links=driver.find_elements(By.TAG_NAME,'a')
print(len(links)) # total number of links on homepage
