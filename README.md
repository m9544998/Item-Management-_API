# Item-Management-
# Item Management API

A simple and professional RESTful API built using Flask and SQLite for managing items. This project allows users to create, view, and delete items while following clean API development practices.

---

## Features

* Add Item
* View All Items
* View Item By ID
* Delete Item
* SQLite Database Integration
* Input Validation
* Error Handling
* Structured JSON Responses
* REST API Design

---

##  Technologies Used

* Python 3
* Flask
* SQLite3
* REST API
* JSON

---

##  Project Structure

```text
item-management-api/
│
├── app.py
├── items.db
├── README.md
└── requirements.txt
```


### 3. Install Dependencies

```bash
pip install flask
```

### 4. Run 

```bash
python app.py
```

Server will start at:

```text
http://127.0.0.1:5000
```

## Add Item

Request

```http
POST /items
```

Request Body

```json
{
    "item_name": "Laptop"
}
```

Response

```json
{
    "message": "Item added successfully",
    "item_id": 1
}
```

Status

```text
201 Created
```

---

## Get All Items

Request

```http
GET /items
```

Response

```json
[
    {
        "id": 1,
        "item_name": "Laptop"
    }
]
```

---

##  Get Item By ID

Request

```http
GET /items/1
```

Response

```json
{
    "id": 1,
    "item_name": "Laptop"
}
```

---
## Delete Item

Reques

```http
DELETE /items/1
```

Response

```json
{
    "message": "Item deleted"
}
```
---

## Best Practices Implemented

* Input Validation
* Error Handling
  
---

## Author

**Maheen Asad**

Flask • SQLite • REST API

---

 If you found this project useful, give it a star on GitHub.
