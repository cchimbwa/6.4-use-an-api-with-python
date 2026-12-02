import requests

BASE_URL = "https://2518zomm0h.execute-api.ap-south-1.amazonaws.com"

print("Creating a new resource...")

new_entry = {
    "name": "Buddy",
    "species": "dog",
    "color": "brown",
    "birth_year": 2020,
    "is_cartoon": False
}

post_response = requests.post(
    f"{BASE_URL}/sandbox",
    json=new_entry
)

print("Response:", post_response.json())

print("Retrieving all resources...")

get_response = requests.get(f"{BASE_URL}/sandbox")

print("Response:", get_response.json())

print("Updating a resource...")

entry_id = post_response.json()["id"]

updated_entry = {
    "name": "Buddy",
    "species": "dog",
    "color": "black",
    "birth_year": 2021,
    "is_cartoon": False
}

put_response = requests.put(
    f"{BASE_URL}/sandbox/{entry_id}",
    json=updated_entry
)

print("Response:", put_response.json())

print("Deleting a resource...")

delete_response = requests.delete(
    f"{BASE_URL}/sandbox/{entry_id}"
)

print("Response:", delete_response.json())
