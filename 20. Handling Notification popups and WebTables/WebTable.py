# 1) Count number of rows and columns
# 2) Read specific row & column data
# 3) Read all rows and columns data
# 4) Read data based on condition (List books name whose author is Mukesh)

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get('https://testautomationpractice.blogspot.com/')

# 1) Count number of rows and columns

# Total number of rows in table
noofrows=len(driver.find_elements(By.XPATH,"//table[@name='BookTable']/tbody/tr")) # 7

# Total number of headers in table
noofcolumns=len(driver.find_elements(By.XPATH,"//table[@name='BookTable']/tbody/tr[1]/th"))

print(noofrows)
print(noofcolumns)

# 2) Read specific row & column data

perticulardataMasterInSelenium=driver.find_element(By.XPATH,"//table[@name='BookTable']/tbody/tr[5]/td[1]")
print(perticulardataMasterInSelenium.text)

java=driver.find_element(By.XPATH,"//table[@name='BookTable']/tbody/tr[3]/td[3]")
print(java.text)

# 3) Read all rows and columns data

for i in range(2,noofrows+1):
    for j in range(1,noofcolumns+1):
        data=driver.find_element(By.XPATH, "//table[@name='BookTable']/tbody/tr["+str(i)+"]/td["+str(j)+"]").text
        print(data,end='     ')
    print()


# 4) Read data based on condition (List books name whose author is Mukesh)
for k in range(2,noofrows+1):
    authorName=driver.find_element(By.XPATH,"//table[@name='BookTable']/tbody/tr["+str(k)+"]/td[2]").text
    if authorName=='Mukesh':
        bookName=driver.find_element(By.XPATH,"//table[@name='BookTable']/tbody/tr["+str(k)+"]/td[1]").text
        price=driver.find_element(By.XPATH,"//table[@name='BookTable']/tbody/tr["+str(k)+"]/td[4]").text
        print(authorName," ",bookName," ",price)
