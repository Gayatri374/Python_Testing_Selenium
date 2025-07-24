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