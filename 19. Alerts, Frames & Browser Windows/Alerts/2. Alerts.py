import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('https://the-internet.herokuapp.com/javascript_alerts')
driver.maximize_window()

# opens alert window
driver.find_element(By.XPATH,"//button[normalize-space()='Click for JS Prompt']").click()
alertwindow=driver.switch_to.alert
print(alertwindow.text)
alertwindow.send_keys('welcome')
time.sleep(3)
# alertwindow.accept() # close alert window by using OK button
alertwindow.dismiss() # close alert window by using Cancel button
time.sleep(5)
