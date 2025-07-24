import pytest
import requests



def test_getrequest_validation():
    header={
        'Content-Type':'application/json'
    }
    base_url='https://reqres.in/api/users/2'
    response=requests.get(base_url,headers=header)
    assert response.status_code==200
    print(response.text)