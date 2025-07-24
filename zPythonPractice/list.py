import requests

payload = {"title": "QA", "body": "testing"}
response = requests.post("https://jsonplaceholder.typicode.com/posts", json=payload)

assert response.status_code == 201