import pytest

class TestClass:
    def test_Loginbyemail(self):
        print('login by email')
        assert 1==1
    def test_Loginbyfacebook(self):
        print('login by facebook')
        assert 1==1
    def test_Loginbytwitter(self):
        print('login by twitter')
        assert 1==1
    @pytest.mark.skip
    def test_Signupbyemail(self):
        print('signup by email')
        assert 1==1

    @pytest.mark.skip
    def test_Signupbyfacebook(self):
        print('signup by facebook')
        assert 1==1

    @pytest.mark.skip
    def test_Signupbytwitter(self):
        print('signup by twitter')
        assert 1==1