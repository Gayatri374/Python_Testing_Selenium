# Interview Question
# Difference between Absolute & Relative Xpaths
# Absolute xpath starts from root html node
# Relative xpath directly jump to element on DOM
# Absolute xpath start with /
# Relative xpath start with //
# In Absolute xpath we use only tags/nodes
# In Relative xpath we use attributes
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get('https://www.flipkart.com/')
driver.maximize_window()

# driver.find_element(By.XPATH,'//*[@id="container"]').click()
# driver.find_element(By.XPATH,"//input[@placeholder='Search for Products, Brands and More']").send_keys('tshirts')


# xpath options
# -------------------
# and
# or
# contains()
# start-with()
# text()

# or atleast one element should match or atleast one attribute should be correct

# driver.find_element(By.XPATH,"//input[@name='q' or @class='Pke_EE']")


# and operator
#
# -----------------------------
#
# driver.find _element(By.XPATH, "//input[@name='organization_name' and @placeholder='Organization']").send_keys("abc")
#
#
#
# First and second both attribute should be correct and match


# Whenever we want to identify elements dynamically then we use:
#
# contains() method or starts-with() method



# IMPORTANT
#
#
#
# When elements are dynamically changes for example there are two buttons start and stop the id is start and stop //*[@id='start'], //*[@id='stop'] this will fail when click on the start and id is stop and click on stop and id is start
#
# that time we will use contains() and start-with() attributes
#
# //*[contains(@id,st)]
#
# //*[starts-with(@id,'st')]

# //*[@id='start' or @id='stop']

driver.find_element(By.XPATH,"//input[id='number']")