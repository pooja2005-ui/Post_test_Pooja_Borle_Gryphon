import requests 
from bs4 import BeautifulSoup
import json

url = 'https://jsonplaceholder.typicode.com/users'
response = requests.get(url)
soup = BeautifulSoup(response.text,"html.parser")

import requests
import json

try:
   
    url = "https://jsonplaceholder.typicode.com/users"
    response = requests.get(url)

    if response.status_code == 200:
        users = response.json()

        print("User Details:\n")
        for i in users:
            print(f"Name  : {i['name']}")
            print(f"Email : {i['email']}")
            print(f"Phone : {i['phone']}")
            print("-" * 40)
        with open("users.json", "w") as file:
            json.dump(users, file, indent=4)

        print(f"\nTotal Users Fetched: {len(users)}")
        print("Data saved successfully in users.json")

    else:
        print(f"Error: Status Code = {response.status_code}")

except requests.exceptions.RequestException as e:
    print("Request Error:", e)

except Exception as e:
    print("Unexpected Error:", e)