import requests

url = "https://official-joke-api.appspot.com/random_joke"

try:
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print("Random Joke")
        print("Setup:", data["setup"])
        print("Punchline:", data["punchline"])
    else:
        print("Error:", response.status_code)

except requests.exceptions.RequestException as e:
    print("Request failed:", e)