import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


class TestLogin:
    def test_Chrome(self):
        self.driver=webdriver.Chrome()
        self.driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
        self.driver.find_element(By.NAME,'username').send_keys('Admin')
        self.driver.find_element(By.NAME,'password').send_keys('admin123')
        self.driver.find_element(By.XPATH,'//button[@type="submit"]').click()

    def test_edge(self):
        self.driver=webdriver.Edge()
        self.driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
        self.driver.find_element(By.NAME, 'username').send_keys('Admin')
        self.driver.find_element(By.NAME, 'password').send_keys('admin123')
        self.driver.find_element(By.XPATH, '//button[@type="submit"]').click()

    def test_firefox(self):
        self.driver=webdriver.Firefox()
        self.driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
        self.driver.find_element(By.NAME, 'username').send_keys('Admin')
        self.driver.find_element(By.NAME, 'password').send_keys('admin123')
        self.driver.find_element(By.XPATH, '//button[@type="submit"]').click()