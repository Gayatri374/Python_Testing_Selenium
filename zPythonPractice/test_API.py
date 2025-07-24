import requests

def test_api_response():
    headers = {
        "Authorization": "Bearer VCbPKO.9a73b5a823ae4100af76af18c35aec10.4a2a0d81",
        "Content-Type": "application/json"
    }

    response = requests.get("https://api.perftest.nue.io/async/graphql", headers=headers)
    print(response.text)  # Optional: to see full error message
    assert response.status_code == 200