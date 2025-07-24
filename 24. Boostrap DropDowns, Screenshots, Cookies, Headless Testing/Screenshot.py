from selenium import webdriver
import os

driver=webdriver.Chrome()
driver.get('https://app.perftest.nue.io/login')
driver.maximize_window()

# driver.save_screenshot('C:\\Users\\Gpotadar\\PycharmProjects\\PYTHON_TRAINING\\pythonProject1\\24. Boostrap DropDowns, Screenshots, Cookies, Headless Testing\\homepage.png')

# Instead of whole path we can use os module
# import os module

# driver.save_screenshot(os.getcwd()+'\\homepage.png')

# we can use save file

driver.get_screenshot_as_file(os.getcwd()+'\\homepage.png')
driver.get_screenshot_as_png()
driver.get_screenshot_as_base64()