import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

chrome_options = Options()
chrome_options.add_argument("--ignore-certificate-errors")
chrome_options.add_argument("--allow-insecure-localhost")  # for localhost/192.x.x.x
chrome_options.add_argument("--disable-web-security")


driver=webdriver.Chrome(options=chrome_options)
driver.implicitly_wait(10)

driver.get('https://192.168.0.148:8085/metricstream/auth/signin.jsp')

win=driver.current_window_handle
print(win)


driver.find_element(By.XPATH,"//a[normalize-space()='Privacy Policy']").click()

windis=driver.window_handles

parent=windis[0]
child=windis[1]
print(parent,child)


driver.switch_to.window(child)
time.sleep(3)
driver.switch_to.window(parent)
time.sleep(3)