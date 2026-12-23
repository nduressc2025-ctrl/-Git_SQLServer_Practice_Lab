from flask import Flask, jsonify, request, send_from_directory
import pyodbc
import os

app = Flask(__name__, static_folder="static")

def get_connection():
    # Set DB_CONNECTION in your environment, or edit this example.
    connection_string = os.getenv(
        "DB_CONNECTION",
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=(localdb)\MSSQLLocalDB;"
        "DATABASE=GitDbPractice;"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )
    return pyodbc.connect(connection_string)

@app.get("/")
def home():
    return send_from_directory("static", "index.html")

@app.get("/api/products")
def get_products():
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT ProductId, ProductName, Price
                FROM dbo.Products
                ORDER BY ProductId DESC
            """)
            rows = cursor.fetchall()
            return jsonify([
                {"id": r.ProductId, "name": r.ProductName, "price": float(r.Price)}
                for r in rows
            ])
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500

@app.post("/api/products")
def add_product():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    try:
        price = float(data.get("price"))
    except (TypeError, ValueError):
        return jsonify({"error": "Enter a valid price."}), 400

    if not name:
        return jsonify({"error": "Product name is required."}), 400
    if price < 0:
        return jsonify({"error": "Price cannot be negative."}), 400

    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO dbo.Products (ProductName, Price) VALUES (?, ?)",
                name, price
            )
            conn.commit()
        return jsonify({"message": "Product added."}), 201
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
