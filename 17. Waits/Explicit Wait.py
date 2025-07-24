from selenium import webdriver
from selenium.common import NoSuchElementException, ElementNotVisibleException, ElementNotSelectableException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver=webdriver.Chrome()
mywait=WebDriverWait(driver,10,poll_frequency=2,ignored_exceptions=[Exception,ExceptionGroup,NoSuchElementException,ElementNotVisibleException,ElementNotSelectableException])

driver.get('https://www.google.com/')
driver.maximize_window()

name=driver.find_element(By.NAME,'q')
name.send_keys('Selenium')
name.submit()

searchlink=mywait.until(EC.presence_of_element_located((By.XPATH,"//h3[text()='Selenium']")))
searchlink.click()















from selenium import webdriver
from selenium.common import NoSuchElementException, ElementNotVisibleException, ElementNotSelectableException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


driver=webdriver.Chrome()
mywait=WebDriverWait(driver,10,poll_frequency=2,ignored_exceptions=[Exception,NoSuchElementException,ExceptionGroup,ElementNotVisibleException,ElementNotSelectableException])


driver.get('url')
driver.maximize_window()


link=mywait.until(EC.presence_of_element_located((By.XPATH,"//tagname(@id='value')"))).send_keys()
















