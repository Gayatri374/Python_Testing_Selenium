import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('https://www.dummyticket.com/dummy-ticket-for-visa-application/')
driver.maximize_window()
driver.implicitly_wait(10)


driver.find_element(By.XPATH,"//span[@id='select2-billing_country-container']").click()
count=driver.find_elements(By.XPATH,"//ul[@id='select2-billing_country-results']/li")
print(len(count))

for ctr in count:
    if ctr.text=='Benin':
        ctr.click()
        break
time.sleep(3)