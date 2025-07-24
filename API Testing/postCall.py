import requests

header={
    'Accept': 'text/plain',
    'Content-Type': 'application/json'
}

request_payload={
    "id": 151,
    "title": "Gayatri API Testing 3",
    "dueDate": "2025-06-16T08:57:54.621Z",
    "completed": True
}

response=requests.post('https://fakerestapi.azurewebsites.net/api/v1/Activities', headers=header,json=request_payload)


print(response.status_code)
print(response.json())

data=response.json()
print(data['id'])

assert response.status_code==200
assert data['id']==151