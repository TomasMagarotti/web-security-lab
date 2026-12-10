# Testing and Validation

## 1. Overview

This document describes the manual tests performed
on the Web Security Lab application.

The objective is to validate the behavior of both
the secure and intentionally vulnerable endpoints
All tests were performed in a controlled local environment.

## 2. Testing Environment

- Application: Flask
- Database: SQLite
- Security testing tool: Burp Suite Community Edition
- Target: http://127.0.0.1:5000

## 3. Test Cases

| Test ID | Description | Endpoint |
|---|---|---|
| T01 | Retrieve published products from Pets category | `/products?category=Pets` |
| T02 | Retrieve published products from Clothing category | `/products?category=Clothing` |
| T03 | Test SQL Injection against the secure endpoint | `/products` |
| T04 | Test SQL Injection against the vulnerable endpoint | `/products-vulnerable` |

## 4. Test Results

### T01 - Pets Category

**Request:**

```http
GET /products?category=Pets
```

**Expected result:**

Two published products:

- Dog leash
- Cat bed

**Result:** Passed.

### T02 - Clothing Category

**Request:**

```http
GET /products?category=Clothing
```

**Expected result:**

Two published products:

- T-shirt
- Sneakers

**Result:** Passed.

### T03 - SQL Injection on Secure Endpoint

**Request:**

```http
GET /products?category=Pets%27%20OR%201%3D1--%20
```

**Expected result:**

An empty JSON array:

```json
[]
```

The application treats the injected input as a literal category value.

**Result:** Passed.

### T04 - SQL Injection on Vulnerable Endpoint

**Request:**

```http
GET /products-vulnerable?category=Pets%27%20OR%201%3D1--%20
```

**Expected result:**

Six products are returned, including the unreleased product.

The injected condition modifies the SQL query logic and bypasses the
published-product filter.

**Result:** Passed.

## 5. Testing Tools

Burp Suite Community Edition was used to:

- Intercept HTTP requests.
- Inspect request parameters.
- Modify HTTP requests using Repeater.
- Analyze server responses.
- Compare secure and vulnerable endpoint behavior.

## 6. Conclusion

The manual tests confirmed that the secure endpoint
uses parameterized SQL queries correctly.

The intentionally vulnerable endpoint allowed SQL Injection,
demonstrating the risks of inserting user-controlled input
directly into SQL statements.

The results reinforce the importance of parameterized queries
and security testing during web application development.

All tests were conducted locally for educational purposes.
