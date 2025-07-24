# we need install requests package through File-->Settings-->ProjectIntrepreter-->+--> requests

from selenium import webdriver
import requests as requests
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('http://www.deadlinkcity.com/')
driver.maximize_window()

# alllinks=driver.find_elements(By.TAG_NAME,'a')
# count=0
#
# for links in alllinks:
#     url=links.get_attribute('href')
#     try:
#         res=requests.head(url)
#     except:
#         None
#     if res.status_code>=400:
#         print(url, 'is broken link')
#         count+=1
#     else:
#         print(url,'is valid link')
# print('Total number of broken url', count)


















alllinks=driver.find_elements(By.TAG_NAME,'a')
count=0

for link in alllinks:
    url=link.get_attribute('href')
    try:
        res=requests.head(url)
    except:
        None
    if res.status_code>=400:
        print(url, 'is broken links')
        count+=1
    else:
        print(url, 'valid links')
print('Total number of links', count)
