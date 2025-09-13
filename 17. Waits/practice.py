from selenium import webdriver
from selenium.common import NoSuchElementException, ElementNotVisibleException, ElementNotSelectableException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver=webdriver.Chrome()
mywait=WebDriverWait(driver,10,poll_frequency=2,ignored_exceptions=[Exception,ExceptionGroup,NoSuchElementException,ElementNotVisibleException,ElementNotSelectableException])

driver.get('https://www.google.com/')
dr=driver.find_element(By.XPATH,"//textarea[@id='APjFqb']")
dr.send_keys('Selenium')
dr.submit()




serachlink=mywait.until(EC.presence_of_element_located((By.XPATH,"//span[normalize-space()='selenium']")))
serachlink.click()




