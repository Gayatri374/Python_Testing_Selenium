import pytest


class TestClass:
    @pytest.fixture()       # This is called Decorator
    def setup(self):
        print('Launching Browser')
        print('Open application')
    def test_Login(self,setup):
        print('this is login test')
    def test_Search(self,setup):
        print('this is search test')
    def test_Advancedsearch(self,setup):
        print('this is advanced search test')