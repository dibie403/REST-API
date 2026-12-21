# Simple Flask Product REST API

A beginner-friendly REST API built with Flask and SQLite. It supports the five basic CRUD operations.

## 1. Install Python

Make sure Python is installed. Check with:

```bash
python --version
```

## 2. Open the project folder

Open a terminal in this folder:

```bash
cd simple-flask-rest-api
```

## 3. Create and activate a virtual environment (recommended)

Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:

```bat
venv\Scripts\activate.bat
```

macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

## 4. Install Flask

```bash
pip install -r requirements.txt
```

## 5. Start the API

```bash
python app.py
```

The API runs at:

`http://127.0.0.1:5000`

The `products.db` database and its table are created automatically when the app starts.

## 6. Test with Postman

Create a Postman request for each operation below. For requests with a JSON body, select **Body → raw → JSON**.

### A. Check that the API is running

- Method: `GET`
- URL: `http://127.0.0.1:5000/`

Expected response:

```json
{
  "message": "Welcome to the Product API"
}
```

### B. Add a product

- Method: `POST`
- URL: `http://127.0.0.1:5000/products`
- Body → raw → JSON:

```json
{
  "name": "Laptop",
  "price": 450000
}
```

Expected: status `201 Created`, with a message and the new product ID.

Add another product if you want, for example:

```json
{
  "name": "Keyboard",
  "price": 15000
}
```

### C. Get all products

- Method: `GET`
- URL: `http://127.0.0.1:5000/products`

Expected: a JSON list containing the products you added.

### D. Get one product

- Method: `GET`
- URL: `http://127.0.0.1:5000/products/1`

Change `1` to the ID returned when you created a product.

### E. Update a product

- Method: `PUT`
- URL: `http://127.0.0.1:5000/products/1`
- Body → raw → JSON:

```json
{
  "name": "Gaming Laptop",
  "price": 650000
}
```

Expected: status `200 OK` and an update confirmation.

### F. Delete a product

- Method: `DELETE`
- URL: `http://127.0.0.1:5000/products/1`

Expected: status `200 OK` and a delete confirmation.

### G. Check an error response

Try:

- Method: `GET`
- URL: `http://127.0.0.1:5000/products/999`

If that product does not exist, the API returns status `404 Not Found`.

## Endpoint summary

| Method | URL | Purpose |
|---|---|---|
| GET | `/` | Check the API |
| GET | `/products` | Get all products |
| GET | `/products/<id>` | Get one product |
| POST | `/products` | Create a product |
| PUT | `/products/<id>` | Update a product |
| DELETE | `/products/<id>` | Delete a product |

## Notes

- This is a learning project, not a production-ready API.
- Data is stored in a local SQLite file named `products.db`.
- The API uses JSON for request data and responses.
- Keep the terminal running while you test the API in Postman.
- Stop the server with `Ctrl + C`.
