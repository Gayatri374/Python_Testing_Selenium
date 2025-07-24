import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()

driver.find_element(By.XPATH,"//input[@name='username']").send_keys('Admin')
driver.find_element(By.XPATH,"//input[@name='password']").send_keys('admin123')
driver.find_element(By.XPATH,"//button[normalize-space()='Login']").click()
driver.find_element(By.XPATH,"//li[1]//a[1]//span[1]").click()
driver.find_element(By.XPATH,"//span[normalize-space()='User Management']//i[@class='oxd-icon bi-chevron-down']").click()
driver.find_element(By.XPATH,"//a[normalize-space()='Users']").click()

rows=driver.find_elements(By.XPATH,"//div[@role='table']/div[2]/div")
print(len(rows))

