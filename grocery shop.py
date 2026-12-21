
from collections import deque
import time


products = {
    "P101": {
        "name": "Rice",
        "quantity": 50,
        "category": "Grains"
    },
    "P102": {
        "name": "Milk",
        "quantity": 20,
        "category": "Dairy"
    },
    "P103": {
        "name": "chips",
        "quantity": 30,
        "category": "junk food"
    },
    "p104": {
        "name": " cooking oil",
        "quantity": 10,
        "category": "grocery"
    }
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


def add_product():
    code = input("Enter product code: ")
    name = input("Enter product name: ")
    quantity = int(input("Enter quantity: "))
    category = input("Enter category: ")

    if code in product_codes:
        print("Product code already exists!")
        return

    products[code] = {
        "name": name,
        "quantity": quantity,
        "category": category
    }

    product_codes.add(code)

    if category not in categories["Grocery"]:
        categories["Grocery"][category] = []

    categories["Grocery"][category].append(code)

    print("Product added successfully!")

def display_products():
    print("\n--- GROCERY PRODUCTS ---")

    for code, details in products.items():
        print(code, "|", details["name"],
              "|", details["quantity"],
              "|", details["category"])

def search_product():
    code = input("Enter product code: ")

    if code in products:
        print(products[code])
        history.append(code)
    else:
        print("Product not found!")


def add_order():
    code = input("Enter product code: ")

    if code not in products:
        print("Product not found!")
        return

    quantity = int(input("Enter order quantity: "))

    if quantity <= 0:
        print("Invalid quantity!")
        return

    if quantity > products[code]["quantity"]:
        print("Insufficient stock!")
        return

    orders.append({
        "code": code,
        "quantity": quantity
    })

    print("Order added successfully!")

def process_order():
    if not orders:
        print("No pending orders!")
        return

    order = orders.popleft()
    code = order["code"]
    quantity = order["quantity"]

    products[code]["quantity"] -= quantity

    print("Order processed successfully!")
    print("Remaining stock:", products[code]["quantity"])

def view_orders():
    for order in orders:
        print(order)

def view_history():
    for code in reversed(history):
        print(code, products[code]["name"])

def previous_product():
    if len(history) < 2:
        print("No previous product!")
    else:
        history.pop()
        code = history[-1]
        print("Previous product:", products[code]["name"])

def display_categories():
    print("\nGrocery")

    for category, codes in categories["Grocery"].items():
        print(category)

        for code in codes:
            print(products[code]["name"])

class Node:
    def __init__(self, code):
        self.code = code
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, code):
        new_node = Node(code)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def display(self):
        current = self.head
        print("HEAD", end="")

        while current:
            print(" ->", products[current.code]["name"], end="")
            current = current.next

        print(" -> None")

def display_linked_list():
    linked = LinkedList()

    for code in products:
        linked.append(code)

    linked.display()

def performance_test():
    test_data = {}

    for i in range(1000):
        test_data["P" + str(i)] = "Product" + str(i)

    target = "P999"
    repetitions = 1000

    start = time.perf_counter()

    for i in range(repetitions):
        test_data.get(target)

    print("Dictionary time:",
          (time.perf_counter() - start) / repetitions)

    records = list(test_data.items())

    start = time.perf_counter()

    for i in range(repetitions):
        for code, name in records:
            if code == target:
                break

    print("Linear search time:",
          (time.perf_counter() - start) / repetitions)

def main():
    while True:
        print("\n===== GROCERY SHOP SYSTEM =====")
        print("1. Add Product")
        print("2. Display Products")
        print("3. Search Product")
        print("4. Add Order")
        print("5. Process Order")
        print("6. Pending Orders")
        print("7. View Search History")
        print("8. Previous Product")
        print("9. Display Linked List")
        print("10. Display Categories")
        print("11. Performance Test")
        print("12. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            display_products()
        elif choice == "3":
            search_product()
        elif choice == "4":
            add_order()
        elif choice == "5":
            process_order()
        elif choice == "6":
            view_orders()
        elif choice == "7":
            view_history()
        elif choice == "8":
            previous_product()
        elif choice == "9":
            display_linked_list()
        elif choice == "10":
            display_categories()
        elif choice == "11":
            performance_test()
        elif choice == "12":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")


print("Grocery Shop System Started Successfully")
main()
