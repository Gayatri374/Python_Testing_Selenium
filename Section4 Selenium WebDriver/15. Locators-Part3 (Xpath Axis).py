import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('https://money.rediff.com/gainers/bse/daily/groupa?src=gain_lose')
driver.maximize_window()

# self
# text_msg=driver.find_element(By.XPATH,"//a[contains(text(),'Tourism Finance')]/self::a").text
# print(text_msg)  # Tourism Finance


# parent
# text_msg=driver.find_element(By.XPATH,"//a[contains(text(),'Tourism Finance')]/parent::td").text
# print(text_msg) # Tourism Finance
# time.sleep(3)

# child
# text_msg=driver.find_elements(By.XPATH,"//a[contains(text(),'Tourism Finance')]/ancestor::tr/child::td")
# print(len(text_msg))

# Ancestor
# text_msg=driver.find_element(By.XPATH,"//a[contains(text(),'Tourism Finance')]/ancestor::tr).text
# print(text_msg)
# It will print whole row
# Tourism Finance A 144.15 144.65 + 0.35 Buy  |  Sell


# Descendant
# text_msg=driver.find_elements(By.XPATH,"//a[contains(text(),'Tourism Finance')]/ancestor::tr/descendant::*")
# print(len(text_msg)) #10

# Following
# text_msg=driver.find_elements(By.XPATH,"//a[contains(text(),'Tourism Finance')]/ancestor::tr/following::*")
# print(len(text_msg)) # 788

# Following-sibling
# text_msg=driver.find_elements(By.XPATH,"//a[contains(text(),'Tourism Finance')]/ancestor::tr/following-sibling::*")
# print(len(text_msg)) #56

# preceding
# text_msg=driver.find_elements(By.XPATH,"//a[contains(text(),'Tourism Finance')]/ancestor::tr/preceding::*")
# print(len(text_msg)) # 2297



# preceding-sibling
text_msg=driver.find_elements(By.XPATH,"//a[contains(text(),'Tourism Finance')]/ancestor::tr/preceding-sibling::*")
print(len(text_msg)) # 192



