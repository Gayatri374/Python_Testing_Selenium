import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('https://demo.nopcommerce.com/')
driver.maximize_window()

# click on links
# driver.find_element(By.LINK_TEXT,'Digital downloads').click()
# driver.find_element(By.PARTIAL_LINK_TEXT,'Digital').click()

# find number of links in page
# links=driver.find_elements(By.TAG_NAME,'a')
links=driver.find_elements(By.XPATH,'//a')
print(len(links))

# print all the link names
for link in links:
    print(link.text)
time.sleep(3)