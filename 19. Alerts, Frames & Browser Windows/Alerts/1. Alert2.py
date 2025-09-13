import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get('https://mypage.rediff.com/login/dologin')


driver.find_element(By.XPATH,"//input[@id='btnLogin']").click()
time.sleep(3)
driver.switch_to.alert.accept()
time.sleep(5)