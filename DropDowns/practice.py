import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get('https://testautomationpractice.blogspot.com/')

driver.maximize_window()

drp=driver.find_element(By.ID,"country")
ll=Select(drp)
#
# kk=ll.select_by_visible_text('France')
# time.sleep(5)

alloptions=ll.options

print(len(alloptions))

for all in alloptions:
    print(all.text)


for opt in alloptions:
    if opt.text=='India':
        opt.click()
        break

time.sleep(3)
