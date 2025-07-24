import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()

driver.get('https://www.naukri.com/')
driver.maximize_window()

driver.implicitly_wait(10)

driver.find_element(By.XPATH,"//a[@id='login_Layer']").click()
driver.find_element(By.XPATH,"//input[@placeholder='Enter your active Email ID / Username']").send_keys('gayatripotadar05@gmail.com')
driver.find_element(By.XPATH,"//input[@placeholder='Enter your password']").send_keys('gayatriP@0831')
driver.find_element(By.XPATH,"//button[normalize-space()='Login']").click()
driver.find_element(By.XPATH,"//img[@alt='naukri user profile img']").click()
driver.find_element(By.XPATH,"//a[normalize-space()='View & Update Profile']").click()
time.sleep(5)
driver.find_element(By.XPATH,"//i[@title='Click here to delete your resume']").click()
driver.find_element(By.XPATH,"//div[@class='lightbox model_open flipOpen']//button[@class='btn-dark-ot'][normalize-space()='Delete']").click()
driver.find_element(By.XPATH, "//input[@type='file']").send_keys('C:\\Users\\Gpotadar\\Pictures\\Resume\\QA 2 Resume\\GAYATRI BALKRISHNA POTADAR CV.pdf')
time.sleep(5)
