import requests
import os

API_KEY = os.environ["API_KEY"]

def get_data():
    response = requests.get("https://example.com/api/data")
    return response.json()

print(get_data())
