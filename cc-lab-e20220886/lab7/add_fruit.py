
import json
import requests

# API Gateway Invoke URL
url = "https://gwnkly6x2c.execute-api.us-east-1.amazonaws.com/v1"

# New fruit information
new_fruit = {
    "name": "Grapes",
    "color": "Green",
    "flavor": "Sour"
}

# POST endpoint
post_url = f"{url}/fruit"

print("=== ADD NEW FRUIT ===")

post_response = requests.post(
    post_url,
    json=new_fruit
)

print("Status Code:", post_response.status_code)
print("Response:", post_response.text)

# GET endpoint
get_url = f"{url}/fruit/Grapes"

print("\n=== GET NEW FRUIT ===")

get_response = requests.get(
    get_url,
    params={"color": "Green"}
)

print("Status Code:", get_response.status_code)
print(json.dumps(get_response.json(), indent=4))
