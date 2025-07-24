from selenium import webdriver

driver=webdriver.Chrome()
driver.get('https://money.rediff.com/gainers/bse/daily/groupa?src=gain_lose')

print(driver.title)
print(driver.current_url)
# print(driver.print_page())

driver.close()