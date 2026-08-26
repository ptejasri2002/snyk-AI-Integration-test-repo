import requests

API_KEY = "sk-hardcoded-secret-vulnerable"

def get_data():
    response = requests.get("http://example.com/api/data")
    return response.json()

print(get_data())
