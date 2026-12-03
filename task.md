# In-Class Task: Build a Customers API

## Objective
Build a simple API for managing and retrieving customer information stored in a MySQL database using FastAPI and SQLAlchemy.

## Requirements

### 1. Create a Customer Model
Create a `Customer` model in your `models.py` file with the following fields:

- `id` – Integer, primary key.
- `name` – String, required.
- `email` – String, required.
- `phone` – String, optional.
- `city` – String, optional.

### 2. Create a Customer Response Schema
In your `schemas.py` file, create a `CustomerOut` Pydantic schema containing the fields you want to expose in your API responses.

Configure the schema to work with SQLAlchemy model attributes.

### 3. Create the API Endpoints

Implement the following endpoints in your `main.py` file:

- `GET /customers` – Retrieve and return all customers from the database.
- `GET /customers/{customer_id}` – Retrieve and return a particular customer using their ID.

### 4. Handle Errors

- If a customer with the provided ID does not exist, return a `404 Not Found` response.
- Use `HTTPException` to handle the error.

### 5. Control API Responses

- Use `response_model` to control the fields returned by your endpoints.
- Ensure your API returns only the fields defined in your `CustomerOut` schema.

## Testing

Test your endpoints using FastAPI's `/docs` interface.

Ensure that:

- `GET /customers` returns all available customers.
- `GET /customers/{customer_id}` returns the correct customer.
- Requesting a customer ID that does not exist returns a `404` response.

## Expected Outcome

By the end of this task, you should have a working Customers API connected to your MySQL database, capable of retrieving all customers and retrieving an individual customer by ID.