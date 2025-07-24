from selenium import webdriver

driver=webdriver.Chrome()
driver.get('https://demo.nopcommerce.com/')

# capture cookies from the browser
cookies=driver.get_cookies()
print('size of cookies:', len(cookies))

# Print details of all cookies

# for c in cookies:
#     # print(c)
#     # print(c.get('name'))
#     print(c.get('name'),":",c.get('value'))

# Add new cookie to the browser

driver.add_cookie({'name':'ABC','value':'1234'})
cookies=driver.get_cookies()
print('size of cookies after adding new one:',len(cookies))

# Delete particular cookies
driver.delete_cookie('ABC')
cookies=driver.get_cookies()
print('size of cookies after deleting one cookie:',len(cookies))

# Delete all cookies
driver.delete_all_cookies()
cookies=driver.get_cookies()
print('size of cookies after deleting all cookies:',len(cookies))