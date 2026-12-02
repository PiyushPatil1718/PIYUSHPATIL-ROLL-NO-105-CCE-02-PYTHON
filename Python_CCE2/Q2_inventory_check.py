# Piyush Vishwanath Patil | Roll No. 105
# Python CCE-2 | Q2: Conditional Statements and Inventory Management
products = {
    "P101": {"name": "Laptop", "quantity": 15, "unit_price": 55000},
    "P102": {"name": "Mobile", "quantity": 25, "unit_price": 25000},
    "P103": {"name": "Tablet", "quantity": 12, "unit_price": 18000},
    "P104": {"name": "Printer", "quantity": 8, "unit_price": 12000},
    "P105": {"name": "Monitor", "quantity": 10, "unit_price": 15000},
}
product_id = input("Enter Product ID: ").strip().upper()
try:
    required_quantity = int(input("Enter quantity required: "))
    if required_quantity <= 0:
        print("Quantity must be greater than zero.")
    elif product_id not in products:
        print("Product is not available in the database.")
    else:
        item = products[product_id]
        if required_quantity > item["quantity"]:
            print(f"Insufficient stock. Available quantity: {item['quantity']}")
        else:
            print("Product found:", item["name"])
            print("Available quantity:", item["quantity"])
            print(f"Unit price: Rs. {item['unit_price']:,}")
except ValueError:
    print("Invalid input. Enter quantity as a whole number.")
