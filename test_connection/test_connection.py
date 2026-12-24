import requests
from getpass import getpass
import json

API_KEY = getpass("Enter:").strip()
API_URL = "https://www.goldapi.io/api/price/XAU/USD"

print("API Key loaded:", bool(API_KEY))

headers = {
    "x-access-token": API_KEY,
    "Content-Type": "application/json"
}


response = requests.get(
    API_URL,
    headers=headers,
    timeout=30
)

print(response.status_code)

if response.status_code == 200:
    data = response.json()
    # Check the data type
    print(type(data))

    # Check the number of top-level keys
    print(len(data))

    # Display all top-level keys
    print(data.keys())  
    print(data)
else:
    print(response.text)


