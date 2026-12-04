import requests
BASE_URL = "https://2518zomm0h.execute-api.ap-south-1.amazonaws.com/sandbox"

# 1. POST /sandbox - Create a new sandbox entry
print("Creating a new resource...")
new_entry = {
    "name": "Pal",
    "species": "dog",
    "color": "cream",
    "birth_year": 1996,
    "is_cartoon": True,
}
post_response = requests.post(BASE_URL, json=new_entry)
post_json = post_response.json()
print("Response:", post_json)

# Grab the ID from the POST response for PUT and DELETE
entry_id = post_json["id"]

# 2. GET /sandbox - Get all sandbox entries
print("\nRetrieving all resources...")
get_response = requests.get(BASE_URL)
print("Response:", get_response.json())

# 3. PUT /sandbox/ID - Update the sandbox entry by ID
print("\nUpdating a resource...")
updated_entry = {
    "name": "Pal",
    "species": "dog",
    "color": "golden",
    "birth_year": 1996,
    "is_cartoon": True,
}
put_response = requests.put(f"{BASE_URL}/{entry_id}", json=updated_entry)
print("Response:", put_response.json())

# 4. DELETE /sandbox/ID - Delete the sandbox entry by ID
print("\nDeleting a resource...")
delete_response = requests.delete(f"{BASE_URL}/{entry_id}")
print("Response:", delete_response.json())