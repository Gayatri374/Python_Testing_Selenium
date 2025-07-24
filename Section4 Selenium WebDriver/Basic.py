# Test Case
# Open web Browser (Chrome/firefox/IE)
# Open URL https://admin-demo.nopcommerce.com/login
# Provide Email (admin@youstore.com)
# Provide password (admin)
# Click on Login
# Capture title of the dashboard page  (Actual title)
# Varify title of the page: "Dashboard / nopCommerce administration" (Expected)
# Close Browser

import time

from selenium import webdriver
from selenium.webdriver.common.by import By

#from selenium.webdriver.chrome import Service
#service_obj=Service("C:\Users\Gpotadar\Downloads\'chromedriver_win32\chromedriver.exe")

#driver = webdriver.Chrome(service=service_obj)
driver=webdriver.Edge()
driver.get('https://dream-platform-8621-dev-ed.scratch.my.salesforce.com/')


# 34.Maximising window, Printing Title, Printing current_url

driver.maximize_window()
print(driver.title)
print(driver.current_url)

driver.find_element(By.NAME, 'username').send_keys('gayatri.potadar+1681765486@nue.io')
driver.find_element(By.NAME,'pw').send_keys('a@6odvUqsrias')
driver.find_element(By.NAME, 'Login').click()
time.sleep(3)

actual_title=driver.title
exp_title= "Login | Salesforce"

# if actual_title==exp_title:
#     print('Test Pass')
# else:
#     print('Not Matching')

# mm = invoke_chrome.find_element(By.CLASS_NAME, 'signin-msg-summary-heading').text
# print(mm)

# assert 'Invalids' in mm

time.sleep(10)
driver.close()

