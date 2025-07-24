import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('https://www.selenium.dev/documentation/webdriver/actions_api/wheel/')
driver.maximize_window()
driver.implicitly_wait(10)


# Scroll down page by pxel
# driver.execute_script('window.scrollBy(0,3000)','')
# value=driver.execute_script('return window.pageYOffset;')
# print('Number of pixel moved:',value)


#  Scroll down the page till the element is visible
# flag=driver.find_element(By.XPATH,"//h2[@id='scroll-by-given-amount']")
# driver.execute_script('arguments[0].scrollIntoView();',flag)
# value=driver.execute_script('return window.pageYOffset;')
# print('Number of pixel moved:',value)


# Scroll down page till end
driver.execute_script('window.scrollBy(0,document.body.scrollHeight)')

time.sleep(5)
# Scroll up to starting point
driver.execute_script('window.scrollBy(0,-document.body.scrollHeight)')


time.sleep(5)