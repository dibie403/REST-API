from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DATABASE = "products.db"


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return jsonify({"message": "Welcome to the Product API"})


@app.route("/products", methods=["GET"])
def get_products():
    conn = get_db_connection()
    products = conn.execute("SELECT * FROM products").fetchall()
    conn.close()

    return jsonify([dict(product) for product in products])


@app.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    conn = get_db_connection()
    product = conn.execute(
        "SELECT * FROM products WHERE id = ?", (product_id,)
    ).fetchone()
    conn.close()

    if product is None:
        return jsonify({"error": "Product not found"}), 404

    return jsonify(dict(product))


@app.route("/products", methods=["POST"])
def add_product():
    data = request.get_json()

    if not data or "name" not in data or "price" not in data:
        return jsonify({"error": "Please provide name and price"}), 400

    try:
        price = float(data["price"])
    except (TypeError, ValueError):
        return jsonify({"error": "Price must be a number"}), 400

    if not data["name"] or price < 0:
        return jsonify({"error": "Name is required and price cannot be negative"}), 400

    conn = get_db_connection()
    cursor = conn.execute(
        "INSERT INTO products (name, price) VALUES (?, ?)",
        (data["name"], price)
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()

    return jsonify({
        "message": "Product created successfully",
        "id": new_id
    }), 201


@app.route("/products/<int:product_id>", methods=["PUT"])
def update_product(product_id):
    data = request.get_json()

    if not data or "name" not in data or "price" not in data:
        return jsonify({"error": "Please provide name and price"}), 400

    try:
        price = float(data["price"])
    except (TypeError, ValueError):
        return jsonify({"error": "Price must be a number"}), 400

    if not data["name"] or price < 0:
        return jsonify({"error": "Name is required and price cannot be negative"}), 400

    conn = get_db_connection()
    cursor = conn.execute(
        "UPDATE products SET name = ?, price = ? WHERE id = ?",
        (data["name"], price, product_id)
    )
    conn.commit()
    updated = cursor.rowcount
    conn.close()

    if updated == 0:
        return jsonify({"error": "Product not found"}), 404

    return jsonify({"message": "Product updated successfully"})


@app.route("/products/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    conn = get_db_connection()
    cursor = conn.execute(
        "DELETE FROM products WHERE id = ?", (product_id,)
    )
    conn.commit()
    deleted = cursor.rowcount
    conn.close()

    if deleted == 0:
        return jsonify({"error": "Product not found"}), 404

    return jsonify({"message": "Product deleted successfully"})


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
