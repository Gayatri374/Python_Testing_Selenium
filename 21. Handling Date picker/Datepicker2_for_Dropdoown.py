import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get('https://www.dummyticket.com/dummy-ticket-for-visa-application/')
driver.maximize_window()

driver.find_element(By.XPATH,"//input[@id='dob']").click()
DATEPICKER_MONTH=Select(driver.find_element(By.XPATH,"//select[@aria-label='Select month']"))
DATEPICKER_MONTH.select_by_visible_text('Jan')
DATEPICKER_YEAR=Select(driver.find_element(By.XPATH,"//select[@aria-label='Select year']"))
DATEPICKER_YEAR.select_by_visible_text('2000')

alldate=driver.find_elements(By.XPATH,"//table[@class='ui-datepicker-calendar']/tbody/tr/td/a")

for date in alldate:
    if date.text=='5':
        date.click()
        break



time.sleep(3)