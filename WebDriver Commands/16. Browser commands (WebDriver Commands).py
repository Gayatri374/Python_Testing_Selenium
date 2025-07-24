# Interview Question
#
# Difference between close() and Quit()
#
# ----------------------------------------------------------
#
# close() - 1. Using close() we can close the browser but still the process keep on running process will not killed
#
# 2. It will close one browser at a time
#
# 3. Close single browser window (Where driver focused)
#
# -----------------------------------------------------------------------
#
# quit() - 1. It will close the browser along with the process and process also automatically killed
#
# 2. it will close all the browser  if we have 10 browser it will close 10 browser
#
# 3. close multiple browser windows
#
# 4. it is internally killing the process of chrome browser

import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
driver.maximize_window()
time.sleep(5)

driver.find_element(By.LINK_TEXT,"OrangeHRM, Inc").click()
time.sleep(5)

# driver.close()
driver.quit()

