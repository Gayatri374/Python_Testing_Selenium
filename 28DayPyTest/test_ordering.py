import pytest

class TestClass:
    @pytest.mark.third
    def testmethodC(self):
        print('Method C')

    @pytest.mark.fourth
    def testmethodD(self):
        print('Method D')

    @pytest.mark.fifth
    def testmethodE(self):
        print('Method E')

    @pytest.mark.first
    def testmethodA(self):
        print('Method A')

    @pytest.mark.second
    def testmethodB(self):
        print('Method B')
