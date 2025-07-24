import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get('https://jqueryui.com/datepicker/')
driver.maximize_window()

driver.switch_to.frame(0) # switch to frame
# driver.find_element(By.XPATH,"//input[@id='datepicker']").send_keys("04/02/2025")

year='2000'
month='January'
date='5'

driver.find_element(By.XPATH,"//input[@id='datepicker']").click()


while True:
    mon=driver.find_element(By.XPATH,"//span[@class='ui-datepicker-month']").text
    yr=driver.find_element(By.XPATH,"//span[@class='ui-datepicker-year']").text

    if mon==month and yr==year:
        break;
    else:
        driver.find_element(By.XPATH,"//span[@class='ui-icon ui-icon-circle-triangle-w']").click() #previous arrow mark

# select date
dates=driver.find_elements(By.XPATH,"//table[@class='ui-datepicker-calendar']/tbody/tr/td/a")

for ele in dates:
    if ele.text==date:
        ele.click()
        break


time.sleep(3)