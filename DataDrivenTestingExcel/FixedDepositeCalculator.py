import time

from selenium import webdriver
from DataDrivenTestingExcel import XLUtils


driver=webdriver.Chrome()
driver.get('https://www.moneycontrol.com/fixed-income/calculator/state-bank-of-india-sbi/fixed-deposite-calculator-SBI-BSB001.html')
driver.maximize_window()
file='C:\\Users\\Gpotadar\\Downloads\\ClassExamples (2)\\ClassExamples\\caldata.xlsx'
XLUtils.getRowCount()
time.sleep(5)