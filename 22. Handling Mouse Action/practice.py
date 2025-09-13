import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

# driver=webdriver.Chrome()
# driver.implicitly_wait(10)
# driver.get('https://swisnl.github.io/jQuery-contextMenu/demo.html')
# driver.maximize_window()
#
#
# button=driver.find_element(By.XPATH,"//span[@class='context-menu-one btn btn-neutral']")
#
#
#
# act=ActionChains(driver)
# act.context_click(button).perform()
# time.sleep(3)

# Move to element

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get('https://testautomationpractice.blogspot.com/')
driver.maximize_window()

point=driver.find_element(By.XPATH,"//button[normalize-space()='Point Me']")
Mob=driver.find_element(By.XPATH,"//a[normalize-space()='Mobiles']")



act=ActionChains(driver)
act.move_to_element(point).move_to_element(Mob).perform()
time.sleep(5)