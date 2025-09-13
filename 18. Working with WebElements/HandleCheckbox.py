import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get('https://testautomationpractice.blogspot.com/')
driver.maximize_window()

# select the specific checkbox
# sel=driver.find_element(By.XPATH,"//input[@id='sunday']")
# sel.click()
# print(sel.is_selected())

# select all the checkbox

checkboxes=driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@id,'day')]")
print(len(checkboxes)) #7

# To select checkboxes
# 1) Approach 1
# for i in range(len(checkboxes)):
#     checkboxes[i].click()
#
# # 2) Approach 2
for check in checkboxes:
    check.click()
time.sleep(3)
#
#
# # 3) Select multiple checkboxes by choice
#
# # for check in checkboxes:
# #     we=check.get_attribute('id')
# #     if we=='tuesday' or we=='thursday':
# #         check.click()
# # time.sleep(3)
#
# # 4) Select last two checkboxes
#
# # for i in range(len(checkboxes)-2, len(checkboxes)):
# #     checkboxes[i].click()
# # time.sleep(3)
#
# # (len(checkboxes)-2, len(checkboxes)) = 7-2, 7 = range(5,7) = 6,7
#
# # 5) Select first two checkboxes
#
# # for i in range(len(checkboxes)):
# #     if i<2:
# #         checkboxes[i].click()
# # time.sleep(3)
#
# # 6) clearing all selected checkboxes
#
# for check in checkboxes:
#     if check.is_selected():
#         check.click()
time.sleep(3)