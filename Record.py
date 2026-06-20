n = int(input("Enter number of items: "))
items = {}
for i in range(n):
    item_no = int(input("\nEnter Item Number: "))
    name = input("Enter Item Name: ")
    price = float(input("Enter Price: "))
    quantity = int(input("Enter Quantity: "))
    items[item_no] = {
        "name": name,
        "price": price,
        "quantity": quantity
    }
print("\nItem Records:")
for item_no, details in items.items():
    print(f"Item No: {item_no}")
    print(f"  Name     : {details['name']}")
    print(f"  Price    : {details['price']}")
    print(f"  Quantity : {details['quantity']}")