import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('https://demo.nopcommerce.com/')
driver.maximize_window()

# Find Element - Returns single WebElement

# 1). Locators matching with the single element
# element=driver.find_element(By.XPATH,"//input[@id='small-searchterms']")
# element.send_keys('books')

# 2). Locators matching with the multiple elements

# element=driver.find_element(By.XPATH,"//div[@class='footer']//a")
# print(element.text) # prints first link from footer "sitemap"

# 3) Element not available then throw NoSuchElementException

# element=driver.find_element(By.LINK_TEXT,'Log')
# element.click()

# ---------------------------------------------------------------------------------------------

# Find Elements - Returns multiple WebElement
# Find elements always returns a list collection


# 1) Locators matching with the single elements
# elements=driver.find_elements(By.XPATH,"//input[@id='small-searchterms']")
# print(len(elements)) # 1
# print(elements[0].text)
# elements[0].send_keys('books')

# 2) Locators matching with the multiple elements
# elements=driver.find_elements(By.XPATH,"//div[@class='footer']//a")
# print(len(elements))
# print(elements[0].text) # we will 0 to capture first element and 1 to capture second
# elements[0].click()

# if we want to capture all text at a time we will use for loop
# for ele in elements:
#     print(ele.text)
# time.sleep(5)


# 3) Elements not available it will return zero instead of NoSuchElementException

elements=driver.find_elements(By.LINK_TEXT,"Log")
print(len(elements))