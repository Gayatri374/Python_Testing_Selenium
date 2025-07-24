# import pytest
#
# class TestClass:
#     @pytest.fixture()
#     def setup(self):
#         print('Lauch')
#         yield
#         print('Close')
#     def testmethod1(self,setup):
#         print('method1')
#     def testmethod2(self,setup):
#         print('method2')
#     def testmethod3(self,setup):
#         print('method3')


import pytest

class Test_practice:
    @pytest.fixture()
    def setup(self):
        print('start')
        yield
        print('stop')
    def testlogin(self,setup):
        print('one')
    def testclick(self,setup):
        print('two')
    def testregister(self,setup):
        print('three')
