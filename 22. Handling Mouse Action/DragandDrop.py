import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('https://www.globalsqa.com/demo-site/draganddrop/#Photo%20Manager')
driver.maximize_window()

src_ele=driver.find_element(By.XPATH,"//h5[normalize-space()='High Tatras']")
tar_ele=driver.find_element(By.XPATH,"//div[@id='trash']")

drg=ActionChains(driver)
drg.drag_and_drop(src_ele,tar_ele).perform()

time.sleep(5)