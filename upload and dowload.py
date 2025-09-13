from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/howto/howto_html_file_upload_button.asp")

# Locate file input and send file path
upload_element = driver.find_element(By.XPATH, "//input[@type='file']")
upload_element.send_keys(r"C:\Users\Gpotadar\Downloads\Test_Results.xlsx")

time.sleep(3)
driver.quit()