from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('https://www.selenium.dev/selenium/docs/api/java/index.html?overview-summary.html')
driver.maximize_window()

driver.switch_to.frame("name of the frame")
driver.find_element(By.XPATH,"//a[normalize-space()='org.openqa.selenium']").click()
driver.switch_to.default_content() # go back to main page


driver.switch_to.frame("name of the frame")
driver.find_element(By.XPATH,"//a[normalize-space()='WebDriver']").click()
driver.switch_to.default_content() # go back to main page

driver.switch_to.frame("name of the frame")
driver.find_element(By.XPATH,"//a[normalize-space()='Help']").click()

