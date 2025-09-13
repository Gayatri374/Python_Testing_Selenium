import requests

header={
    'Accept': 'text/plain',
    'Content-Type': 'application/json',
    'Authorization' : 'Bearer 6d444452c972e42dd32398a783ce5a8fa546b30e49909f7304dccb9b72224d9a'
}

body = {
    "id": 79,
    "name": "Bankim Pillai",
    "email": "pillai_bankim@paridffan.test",
    "gender": "female",
    "status": "active"
}

response=requests.post('https://gorest.co.in/public/v2/users', headers=header,json=body)
print(response.json())
assert response.status_code==201

getResponse=requests.get('https://gorest.co.in/public/v2/users'+'/'+str(response.json()['id']),headers=header)
print(getResponse)


