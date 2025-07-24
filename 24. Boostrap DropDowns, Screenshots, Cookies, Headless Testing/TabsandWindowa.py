import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
# driver.get('https://demo.nopcommerce.com/')
# driver.maximize_window()
#
# reglink=Keys.CONTROL+Keys.ENTER
# driver.find_element(By.LINK_TEXT,"Register").send_keys(reglink)
# win=driver.window_handles
# sec=win[1]
# driver.switch_to.window(sec)


# New Tab - selenium4: Open a new tab and switches to new tab

driver.get('https://demo.nopcommerce.com/')
driver.switch_to.new_window('tab')
driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')

# New window - selenium4: Open a new browser window and switches to new window
driver.get('https://demo.nopcommerce.com/')
driver.switch_to.new_window('window')
driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')

time.sleep(3)