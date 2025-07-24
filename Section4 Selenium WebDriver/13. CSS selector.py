# Css and Xpath are customised locators we cannot directly find css selector in our HTML
import time

# Css and Xpath are customised locators we cannot directly find css selector in our HTML
# CSS selector we can write in a different ways
# Tag and ID combination
# Tag and Class combination
# Tag and attribute combination
# Tag, class and attribute

from selenium import webdriver
import time

from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('https://partnerportal.udemy.com/user/login/')
driver.maximize_window()


# Tag and Id for ID we will use #
# tagname#valueofId  -->  input#email --> #email
driver.find_element(By.CSS_SELECTOR,'input#UserName').send_keys('gayatripotadar05@gmail.com')
# driver.find_element(By.CSS_SELECTOR,'#UserName').send_keys('gayatripotadar05@gmail.com')

# Tag and class name for class name we will use .
# tagname.valueofclass --> input.input.password-input --> .password-input
driver.find_element(By.CSS_SELECTOR,'input.password-input').send_keys('gayatriP@0831')
# driver.find_element(By.CSS_SELECTOR,'.password-input').send_keys('gayatriP@0831')

# Tag and attribute
# Tag and attribute combination ---> tagname[attribute=value] --> input[type=button]

driver.find_element(By.CSS_SELECTOR, "input[type=button]").click()

# Tag, class and attribute
# driver.find_element(By.CSS_SELECTOR, 'input.username-input[type=text]').send_keys('1243')

time.sleep(3)
