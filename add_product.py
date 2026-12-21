
import requests

url = "http://127.0.0.1:5000/products"

products = [
    {"name": "Samsung Galaxy S25", "price": 1200000},
    {"name": "iPhone 16 Pro", "price": 1800000},
    {"name": "HP EliteBook 840", "price": 950000},
    {"name": "Dell Latitude 7490", "price": 450000},
    {"name": "MacBook Air M3", "price": 2200000},
    {"name": "Logitech Wireless Mouse", "price": 18000},
    {"name": "Mechanical Keyboard", "price": 35000},
    {"name": "Samsung 1TB SSD", "price": 120000},
    {"name": "Oraimo Power Bank", "price": 45000},
    {"name": "Sony Bluetooth Headphones", "price": 85000}
]

for product in products:
    response = requests.post(url, json=product)

    print("Product:", product["name"])
    print("Status:", response.status_code)
    print("Response:", response.json())
    print("-" * 40)
