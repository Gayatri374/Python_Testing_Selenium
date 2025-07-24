import pytest

class TestClass:
    @pytest.mark.parametrize('num1,num2',[(1,1),(2,3),(4,4),(5,6)])
    def test_calculation(self,num1,num2):
        assert num1==num2   