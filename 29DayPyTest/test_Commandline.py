from selenium import webdriver
from selenium.webdriver.common.by import By


class TestCLI:
    def test_Login(self,setup):
        self.driver=setup
        self.driver.implicitly_wait(10)
        self.driver.get('https://app-ability-774-dev-ed.scratch.my.salesforce.com/')
        self.driver.find_element(By.ID,'username').send_keys('gayatri.potadar+1830517633@nue.io')
        self.driver.find_element(By.ID,'password').send_keys('vQsi2nanum*di')
        self.driver.find_element(By.ID,'Login').click()
        try:
            self.status=self.driver.find_element(By.XPATH,"//span[@title='Setup']").is_displayed()
            self.driver.close()
            assert self.status==True
        except:
            self.driver.close()
            assert self.status==False