
import boto3

# Connect to DynamoDB
dynamodb = boto3.resource("dynamodb", region_name="us-east-1")
table = dynamodb.Table("Fruits")

# Initial fruit data
fruits = [
    {"Name": "Apple", "Color": "Red", "Flavor": "Sweet"},
    {"Name": "Apple", "Color": "Green", "Flavor": "Sour"},
    {"Name": "Lemon", "Color": "Yellow", "Flavor": "Sour"}
]

# Insert fruits
for fruit in fruits:
    table.put_item(Item=fruit)
    print(f"Inserted: {fruit}")

print("All fruits inserted successfully!")
