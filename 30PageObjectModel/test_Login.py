from selenium import webdriver
from LoginPageObjectModel import LoginPage



class TestLogin:
    def test_Login(self):
        self.driver=webdriver.Chrome()
        self.driver.get('https://app-ability-774-dev-ed.scratch.my.salesforce.com/')
        self.driver.implicitly_wait(10)
        self.driver.maximize_window()

        self.lp=LoginPage(self.driver)
        self.lp.setUserName('gayatri.potadar+1830517633@nue.io')
        self.lp.setPassword('vQsi2nanum*di')
        self.lp.clickLogin()
        self.act=self.driver.title
        self.driver.close()
        assert self.act == 'Lightning Experience'