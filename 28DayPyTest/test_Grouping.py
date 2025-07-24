import pytest

class TestClass:

    @pytest.mark.sanity
    def test_Loginbyemail(self):
        print('Login by Email')
        assert 1==1

    @pytest.mark.sanity
    def test_Loginbyfacebook(self):
        print('Login by Facebook')
        assert 1==1

    @pytest.mark.sanity
    @pytest.mark.regression
    def test_Loginbytwitter(self):
        print('Login by twitter')
        assert 1==1

    @pytest.mark.sanity
    @pytest.mark.regression
    def test_Signupbyemail(self):
        print('Signup by Email')
        assert 1==1

    @pytest.mark.regression
    def test_Signupbyfacebook(self):
        print('Sign up by facebook')
        assert 1==1

    @pytest.mark.regression
    def test_Signupbytwitter(self):
        print('Sign up by twitter')
        assert 1==1