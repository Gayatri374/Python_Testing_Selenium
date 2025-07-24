import pytest
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


class TestCLI:
    @pytest.mark.parametrize('user,pwd',[("gayatri.potadar+1830517633@nue.io","vQsi2nanum*di"),("aaa","bbb")])
    def test_Login(self,user,pwd):
        self.driver=webdriver.Chrome()
        self.driver.implicitly_wait(10)
        self.driver.get('https://app-ability-774-dev-ed.scratch.my.salesforce.com/')
        self.driver.find_element(By.ID,'username').send_keys(user)
        self.driver.find_element(By.ID,'password').send_keys(pwd)
        self.driver.find_element(By.ID,'Login').click()
        try:
            self.status=self.driver.find_element(By.XPATH,"//span[@title='Setup']").is_displayed()
            self.driver.close()
            assert self.status==True
        except:
            self.driver.close()
            assert self.driver==False