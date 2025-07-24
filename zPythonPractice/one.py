from selenium import webdriver
from selenium.common import NoSuchElementException, ElementNotVisibleException, ElementNotSelectableException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver=webdriver.Chrome()
driver.get('https://nosoftware-enterprise-7790-dev-ed.scratch.my.salesforce.com')

print(driver.title)
print(driver.current_url)
print(driver.page_source)

driver.find_element(By.XPATH,"//")