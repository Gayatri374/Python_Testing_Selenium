import requests

para={
    'page': 1,
    'per_page': 4
}


response=requests.get('https://gorest.co.in/public/v2/users',params=para)
print(response.json())
assert response.status_code==200