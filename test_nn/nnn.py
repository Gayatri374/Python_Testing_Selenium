import pytest

class TestLogin:
    pytest.fixture()
    def setup(self):
        print('Yes')
        yield
        print('No')
    def testlogin(self,setup):
        print('yy')
    def testsearch(self,setup):
        print('ii')




driver.find_element(By.XPATH, "//tagname[contains(@id, 'value')]")

"//tagname[starts-with(@id, 'value')]"
"//tagname[text()='value']"
