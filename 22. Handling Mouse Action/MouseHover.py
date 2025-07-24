import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()

driver.find_element(By.XPATH,"//input[@name='username']").send_keys('Admin')
driver.find_element(By.XPATH,"//input[@name='password']").send_keys('admin123')
driver.find_element(By.XPATH,"//button[normalize-space()='Login']").click()


admin=driver.find_element(By.XPATH,"//a[@class='oxd-main-menu-item active']")
usermanagement=driver.find_element(By.XPATH,"//span[normalize-space()='User Management']")
user=driver.find_element(By.XPATH,"//ul[@class='oxd-dropdown-menu']//li")

# Mouse Hover Action
# For Moves hover we can use method called "move_to_element"

act=ActionChains(driver)
act.move_to_element(admin).move_to_element(usermanagement).move_to_element(user).click().perform()