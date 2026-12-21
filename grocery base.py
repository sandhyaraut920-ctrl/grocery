
from collections import deque
import time

# Grocery Products
products = {
    "P101": {"name": "Rice", "quantity": 50, "category": "Grains"},
    "P102": {"name": "Wheat", "quantity": 40, "category": "Grains"},
    "P103": {"name": "Sugar", "quantity": 30, "category": "Grains"},
    "P104": {"name": "Milk", "quantity": 20, "category": "Dairy"},
    "P105": {"name": "Butter", "quantity": 15, "category": "Dairy"},
    "P106": {"name": "Cheese", "quantity": 10, "category": "Dairy"},
    "P107": {"name": "Potato", "quantity": 40, "category": "Vegetables"},
    "P108": {"name": "Onion", "quantity": 35, "category": "Vegetables"},
    "P109": {"name": "Tomato", "quantity": 25, "category": "Vegetables"},
    "P110": {"name": "Apple", "quantity": 20, "category": "Fruits"},
    "P111": {"name": "Banana", "quantity": 30, "category": "Fruits"},
    "P112": {"name": "Orange", "quantity": 25, "category": "Fruits"},
    "P113": {"name": "Tea", "quantity": 15, "category": "Drinks"},
    "P114": {"name": "Coffee", "quantity": 10, "category": "Drinks"},
    "P115": {"name": "Cooking Oil", "quantity": 20, "category": "Oil"}
}

product_codes = set(products.keys())
orders = deque()
history = []

categories = {"Grocery": {}}

for code, details in products.items():
    category = details["category"]

    if category not in categories["Grocery"]:
        categories["Grocery"][category] = []

    categories["Grocery"][category].append(code)
