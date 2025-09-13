import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(5)
driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
driver.maximize_window()
winid=driver.current_window_handle
print(winid)

time.sleep(5)
driver.find_element(By.XPATH,"//a[normalize-space()='OrangeHRM, Inc']").click()
winids=driver.window_handles

parent=winids[0]
child=winids[1]
print(parent,child)

driver.switch_to.window(child)
print(driver.title)
#
# driver.switch_to.window(parent)
# print(driver.title)
#
# # if we have multiple browser window then we will use looping instead of using variables to get title
# for winidi in winids:
#     driver.switch_to.window(winidi)
#     print(driver.title)
#
# # if we want to close particular browser window
# time.sleep(3)
# for winidi in winids:
#     driver.switch_to.window(winidi)
#     if driver.title=='OrangeHRM Human Resources Management Software | OrangeHRM HR Software' and driver.title=='abc':
#         driver.close()