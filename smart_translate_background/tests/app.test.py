import requests

print(
    requests.get(
        "https://api.dictionaryapi.dev/api/v2/entries/en/hi", timeout=10
    ).json()
)
