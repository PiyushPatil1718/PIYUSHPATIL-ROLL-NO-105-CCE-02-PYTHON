# Piyush Vishwanath Patil | Roll No. 105
# Python CCE-2 | Q1: Product Database and Data Structures
products = {
    "P101": {"name": "Laptop", "category": "Electronics", "quantity": 15, "unit_price": 55000},
    "P102": {"name": "Mobile", "category": "Electronics", "quantity": 25, "unit_price": 25000},
    "P103": {"name": "Tablet", "category": "Electronics", "quantity": 12, "unit_price": 18000},
    "P104": {"name": "Printer", "category": "Accessories", "quantity": 8, "unit_price": 12000},
    "P105": {"name": "Monitor", "category": "Accessories", "quantity": 10, "unit_price": 15000},
}
print("ABC RETAIL STORE - PRODUCT DATABASE")
for product_id, item in products.items():
    print(f"{product_id}: {item['name']} | {item['category']} | Stock: {item['quantity']} | Price: Rs. {item['unit_price']:,}")
categories = {item["category"] for item in products.values()}
print("\nUnique categories:")
for category in sorted(categories):
    print("-", category)
print("\nProducts in alphabetical order:")
for name in sorted(item["name"] for item in products.values()):
    print("-", name)
