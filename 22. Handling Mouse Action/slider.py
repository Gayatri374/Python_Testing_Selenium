import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('https://www.jqueryscript.net/demo/Price-Range-Slider-jQuery-UI/')
driver.maximize_window()


min_sld=driver.find_element(By.XPATH,"//span[1]")
max_sld=driver.find_element(By.XPATH,"//span[2]")


print('Location of slider before moving')
print(min_sld.location) # {'x': 59, 'y': 250}
print(max_sld.location) # {'x': 545, 'y': 250}


act=ActionChains(driver)
act.drag_and_drop_by_offset(min_sld,100,0).perform()
act.drag_and_drop_by_offset(max_sld,-40,0).perform()

print('Location of slider after moving')
print(min_sld.location) # {'x': 59, 'y': 250}
print(max_sld.location) # {'x': 545, 'y': 250}


time.sleep(5)