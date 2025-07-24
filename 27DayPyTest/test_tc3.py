import pytest

class TestClass:
    @pytest.fixture()
    def setup(self):
        print('Launching Browser')  # Executes once before every test method
        yield
        print('Closing Browser') # Executes once after every test method
    def test_Login(self,setup):
        print('This is Login Test')
    def test_search(self,setup):
        print('This is search test')
    def test_advancesearch(self,setup):
        print('This is advance search test')