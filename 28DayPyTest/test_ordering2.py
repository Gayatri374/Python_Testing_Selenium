import pytest

class TestClass:
    @pytest.mark.run(order=3)
    def testmethodC(self):
        print('Method C')

    @pytest.mark.run(order=4)
    def testmethodD(self):
        print('Method D')

    @pytest.mark.run(order=5)
    def testmethodE(self):
        print('Method E')

    @pytest.mark.run(order=1)
    def testmethodA(self):
        print('Method A')

    @pytest.mark.run(order=2)
    def testmethodB(self):
        print('Method B')
