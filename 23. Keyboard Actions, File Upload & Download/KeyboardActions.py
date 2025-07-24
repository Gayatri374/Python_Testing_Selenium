# ctrl+A
# ctrl+C
# Tab
# ctrl+v
import time

from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get('https://text-compare.com/')
# driver.maximize_window()

input1=driver.find_element(By.XPATH,"//textarea[@id='inputText1']")
input2=driver.find_element(By.XPATH,"//textarea[@id='inputText2']")

input1.send_keys('Gayatri Potadar')

act=ActionChains(driver)

# act.key_down(Keys.CONTROL)
# act.send_keys('a')
# act.key_up(Keys.CONTROL)
# act.perform()
# or single statement

act.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()

# control c

act.key_down(Keys.CONTROL).send_keys('c').key_up(Keys.CONTROL).perform()

# Tab

act.send_keys(Keys.TAB).perform()

# control v

act.key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()
time.sleep(5)