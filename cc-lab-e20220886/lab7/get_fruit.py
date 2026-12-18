
import json
import requests

# API Gateway Invoke URL
url = "https://gwnkly6x2c.execute-api.us-east-1.amazonaws.com/v1"

# Fruit information
fruit_name = "Apple"
fruit_color = "Red"

# GET endpoint
final_url = f"{url}/fruit/{fruit_name}"

# Send GET request
response = requests.get(
    final_url,
    params={"color": fruit_color}
)

print("Status Code:", response.status_code)
print(json.dumps(response.json(), indent=4))
