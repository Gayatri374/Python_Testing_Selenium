import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
# driver.implicitly_wait(5)
driver.get('https://practice.expandtesting.com/dropdown')
driver.maximize_window()
dropdown=driver.find_element(By.XPATH,"//select[@id='country']")
drp_country=Select(dropdown)

texto=drp_country.select_by_visible_text('India')
# drp_country.select_by_value("AS")
# drp_country.select_by_index(12)
time.sleep(3)

# capture all the options and print them
# alloptions=drp_country.options
# print(len(alloptions)) # 252

# for otp in alloptions:
#     print(otp.text)

# select option from dropdown without using built-in method
# for opt in alloptions:
#     if opt.text =='India':
#         opt.click()
#         break
# time.sleep(3)
#
#
# alloption=driver.find_elements(By.XPATH,"//select[@id='country']/option")
# print(len(alloption))
