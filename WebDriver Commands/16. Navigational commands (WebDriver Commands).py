import time

from selenium import webdriver

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get('https://www.snapdeal.com/')
driver.get('https://www.amazon.com/')
driver.maximize_window()

driver.back()
time.sleep(3)
driver.forward()
time.sleep(3)
driver.refresh()
time.sleep(3)
driver.quit()