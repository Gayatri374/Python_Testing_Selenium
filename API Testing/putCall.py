import requests

header={
    'Accept': 'text/plain'
}

response=requests.get('https://fakerestapi.azurewebsites.net/api/v1/Activities/14',headers=header)

print('before update')
print(response.json())

headerPut={
    'Accept':'text/plain',
    'Content-Type':'application/json'
}

payloadPut={
    "id": 1455,
    "title": "Activity 14",
    "dueDate": "2025-06-17T21:06:22.163501+00:00",
    "completed": True
}


responsePut=requests.put('https://fakerestapi.azurewebsites.net/api/v1/Activities/14',headers=headerPut,json=payloadPut)

print('after update')
print(responsePut.json())



# header = {
#     'Content-Type': 'application/json',
#     'Accept': 'application/json',
#     'nue-api-key': 'VCbPKO.9a73b5a823ae4100af76af18c35aec10.4a2a0d81'
# }
#
#
#
# payload = {
#     "query": "query { PriceBookEntry(where: {product: {name: {_eq: \"Lifecycle Manager\"}}}) "
#              "{ id listPrice name priceBookId productId uomId } }"
# }
#
#
# response=requests.post('https://api.perftest.nue.io/async/graphql',headers=header,json=payload)
#
#
# print(response.status_code)
# print(response.json())
