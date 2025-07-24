import requests
import json

url='https://reqres.in/api/users'

header={
    'Content-Type':'application/json',
    'x-api-key': 'reqres-free-v1'

}

# payload={
#     "name": "morpheus",
#     "job": "leader"
# }


json_file=open('./users.json')
json_load=json.load(json_file)
response=requests.post(url,headers=header,json=json_load)
print(response.status_code)
print(response.text)