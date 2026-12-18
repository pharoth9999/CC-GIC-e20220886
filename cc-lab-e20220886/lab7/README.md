# Cloud Lab 7 Submission — API Gateway and DynamoDB

- **Student name:** THY PHAROTH
- **Student ID:** e20220886
- **Learner Lab user name:** user5623384
- **Date completed:** 2026-12-18


---

## 1. DynamoDB table

![Fruits table](images/01-dynamodb-table.png)

## 2. Table items

![Items in the Fruits table](images/02-dynamodb-items.png)

## 3. REST API resources

![API resources and methods](images/03-api-resources.png)

## 4. GET mapping template

![GET mapping template](images/04-get-mapping-template.png)

## 5. POST /fruit

![POST request](images/05-post-request.png)

## 6. GET /fruit/{name}

![GET request](images/06-get-request.png)

## 7. Stage and Invoke URL

![Stage v1](images/07-stage.png)

## Scripts

- [populate_table.py](populate_table.py)
- [get_fruit.py](get_fruit.py)
- [add_fruit.py](add_fruit.py)

---

## Questions

### 1. `Apple / Red` and `Apple / Green` are two separate items. Why does DynamoDB accept two items with the same `Name`?

Because DynamoDB uses a **composite primary key** consisting of a Partition Key (`Name`) and a Sort Key (`Color`). Both values together must be unique. Therefore, Apple/Red and Apple/Green can exist as separate items.

### 2. Your API's `GET` method sends a `POST` request to DynamoDB. Explain why.

Because DynamoDB uses HTTP POST requests for its API operations, including Query and GetItem. The POST request is sent internally from API Gateway to DynamoDB. The user can still use GET when accessing our REST API.

### 3. What does a mapping template do? Use your GET template as the example: where does each value come from?

A mapping template converts the incoming API request into the JSON format required by DynamoDB.

In our GET template:
- `TableName` comes from the DynamoDB table name (`Fruits`).
- `Name` comes from the URL path parameter (`name`).
- `Color` comes from the URL query parameter (`color`).

The template uses these values to create a DynamoDB request.

### 4. What happened when you called `GET /fruit/Apple` **without** the `color` parameter? Why?

The request could not correctly identify the specific fruit because the `Color` sort key was missing. DynamoDB needs both the partition key and sort key to identify one specific item when using GetItem. Therefore, the request returned an error instead of the expected fruit.

### 5. This API has no server and no Lambda function. Name one advantage and one limit of integrating API Gateway directly with DynamoDB.

**Advantage:** It reduces infrastructure costs and complexity because we do not need to maintain a separate server or Lambda function.

**Limit:** Business logic and data processing are limited. Complex operations and custom validation are harder to implement compared with using Lambda.

---

## Problems and how I solved them (optional)

I encountered validation errors when running my Python scripts. The error indicated that `item` and `tableName` were null.

I checked the request parameters and corrected the missing values to ensure that the DynamoDB requests contained the required table name and item data.

## AI note (optional)

I used ChatGPT to help understand DynamoDB composite keys, API Gateway mapping templates, and Python script errors. I checked the explanations against the AWS lab instructions and tested my scripts in AWS Learner Lab.

## Clean up

- [x] `FruitsAPI` deleted.
- [x] `Fruits` table deleted.
