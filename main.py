# Import libraries
import csv
import os
import matplotlib.pyplot as plt

# Tax rate 
TAX_RATE = 0.07

# File names for storing data
MENU_FILE = "menu.csv"
INVENTORY_FILE = "inventory.csv"
SALES_FILE = "sales_log.csv"
REPORT_IMAGE_FILE = "sales_report.png"

# Base class to store name
class RestaurantRecord:
    def __init__(self, name):
        self.name = name

    # Clean name formatting
    def clean_name(self):
        return " ".join(self.name.strip().title().split())

# Class for menu items
class MenuItem(RestaurantRecord):
    def __init__(self, name, price, prep_time, ingredients):
        super().__init__(name)
        # Price of item
        self.price = price
        # Time to prepare item
        self.prep_time = prep_time
        # Dictionary of ingredients needed
        self.ingredients = ingredients

# Class for inventory items
class InventoryItem(RestaurantRecord):
    def __init__(self, name, quantity, threshold):
        super().__init__(name)
        # Current stock
        self.quantity = quantity
        # Minimum level before restock warning
        self.threshold = threshold

# Starting files for menu, inventory, and sales
def create_default_files():

    # Menu file
    if not os.path.exists(MENU_FILE):
        with open(MENU_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["name", "price", "prep_time", "ingredients"])
            writer.writerow(["Burger", "8.99", "12", "bun:1;patty:1;cheese:1;lettuce:1"])
            writer.writerow(["Tacos", "7.50", "10", "tortilla:2;chicken:1;lettuce:1;salsa:1"])
            writer.writerow(["Caesar Salad", "6.75", "7", "lettuce:2;cheese:1;croutons:1"])
            writer.writerow(["Fries", "3.25", "5", "potato:2;salt:1"])
            writer.writerow(["Drink", "2.50", "2", "lemon:1;sugar:1;cup:1"])

    # Inventory file
    if not os.path.exists(INVENTORY_FILE):
        with open(INVENTORY_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["ingredient", "quantity", "threshold"])

            # Initial stock values
            writer.writerow(["bun", 20, 5])
            writer.writerow(["patty", 20, 5])
            writer.writerow(["cheese", 30, 8])
            writer.writerow(["lettuce", 25, 8])
# %%
            writer.writerow(["tortilla", 30, 8])

            writer.writerow(["chicken", 18, 5])
            writer.writerow(["salsa", 20, 5])
            writer.writerow(["croutons", 15, 5])
            writer.writerow(["potato", 40, 10])
            writer.writerow(["salt", 50, 10])
            writer.writerow(["lemon", 20, 5])
            writer.writerow(["sugar", 25, 5])
            writer.writerow(["cup", 35, 10])

    # Sales file
    if not os.path.exists(SALES_FILE):
        with open(SALES_FILE, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["order_number", "customer", "items", "subtotal", "tax", "total", "prep_time"])

# Convert ingredient string into dictionary
def parse_ingredients(text):
    ingredients = {}

    # Split ingredients using ";"
    for pair in text.split(";"):
        pair = pair.strip().lower()

        if pair == "":
            continue

        name, amount = pair.split(":")
        ingredients[name.strip()] = int(amount.strip())

    return ingredients

# Load menu from CSV file
def load_menu():
    menu = {}

    with open(MENU_FILE, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row["name"].strip().title()

            # Create MenuItem object
            menu[name] = MenuItem(
                name,
                float(row["price"]),
                int(row["prep_time"]),
                parse_ingredients(row["ingredients"])
            )

    return menu

# Load inventory from CSV file
def load_inventory():
    inventory = {}

    with open(INVENTORY_FILE, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row["ingredient"].strip().lower()

            inventory[name] = InventoryItem(
                name,
                int(row["quantity"]),
                int(row["threshold"])
            )

    return inventory

# Save updated inventory back to file
def save_inventory(inventory):
    with open(INVENTORY_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ingredient", "quantity", "threshold"])

        for name, item in inventory.items():
            writer.writerow([name, item.quantity, item.threshold])

# Display menu 
def display_menu(menu):
    print("\n--- MENU ---")

    num = 1
    for item in menu.values():
        print(f"{num}. {item.name:<15} ${item.price:.2f}")
        num += 1

# Check if item can be made
def can_make_item(item, inventory):
    missing = []

    for ing, req in item.ingredients.items():
        # Check if ingredient exists and enough quantity
        if ing not in inventory or inventory[ing].quantity < req:
            missing.append(ing)

    return len(missing) == 0, missing

# Update inventory after order
def update_inventory(item, inventory):
    for ing, req in item.ingredients.items():
        inventory[ing].quantity -= req

# Calculate bill
def calculate_total(cart):
    subtotal = 0
    prep_time = 0

    # Loop through items to calculate totals
    for item in cart:
        subtotal += item.price
        prep_time += item.prep_time

    subtotal = round(subtotal, 2)
    tax = round(subtotal * TAX_RATE, 2)
    total = round(subtotal + tax, 2)

    return subtotal, tax, total, prep_time

# Get the next order number by counting previous orders
def get_next_order_number():
    count = 0

    with open(SALES_FILE, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            count += 1

    return count + 1


# Save order to file
def save_order(customer, cart, subtotal, tax, total, prep_time):
    items = ""

    for item in cart:
        items += item.name + "; "

    items = items.strip("; ")

    # Unique order number
    order_number = get_next_order_number()

    with open(SALES_FILE, "a", newline="") as file:
        writer = csv.writer(file)

        # Save order details
        writer.writerow([order_number, customer, items, f"{subtotal:.2f}", f"{tax:.2f}", f"{total:.2f}", prep_time])
        
def place_order(menu, inventory):
    cart = []
    # Track available stock while building the order
    available_inventory = {name: InventoryItem(item.name, item.quantity, item.threshold)
                           for name, item in inventory.items()}
    menu_list = list(menu.values())

    customer = input("Enter customer name: ")

    while True:
        display_menu(menu)
        choice = input("Select item number or 'done': ")

        if choice == "done":
            break

        try:
            num = int(choice)

            if num < 1 or num > len(menu_list):
                print("Invalid choice")
                continue

            item = menu_list[num - 1]

            # Check inventory before adding
            ok, missing = can_make_item(item, available_inventory)

            if ok:
                cart.append(item)
                update_inventory(item, available_inventory)
                print("Added:", item.name)
            else:
                print("Missing:", missing)

        except:
            print("Invalid input")

    if len(cart) == 0:
        return

    # Update inventory after order
    for item in cart:
        update_inventory(item, inventory)

    subtotal, tax, total, prep = calculate_total(cart)

    save_order(customer, cart, subtotal, tax, total, prep)
    save_inventory(inventory)

    print(f"\nSubtotal: ${subtotal:.2f}")
    print(f"Tax: ${tax:.2f}")
    print(f"Total: ${total:.2f}")
    print(f"Estimated preparation time: {prep} minutes")

def generate_report():
    data = {}

    with open(SALES_FILE, "r") as file:
        reader = csv.DictReader(file)

        # Count how many times each item is sold
        for row in reader:
            for item in row["items"].split(";"):
                item = item.strip()
                if item == "":
                    continue

                if item in data:
                    data[item] += 1
                else:
                    data[item] = 1

    # Bar graph
    plt.figure(figsize=(8, 5))
    plt.bar(data.keys(), data.values(), color="steelblue")
    plt.xlabel("Menu Items")
    plt.ylabel("Quantity Sold")
    plt.xticks(rotation=30)
    plt.title("Restaurant Sales Report")
    plt.gca().yaxis.get_major_locator().set_params(integer=True)
    plt.tight_layout()
    plt.savefig(REPORT_IMAGE_FILE, dpi=150)
    plt.close()

def main():
    create_default_files()

    menu = load_menu()
    inventory = load_inventory()

    while True:
        print("\n1. Order")
        print("2. Report")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            place_order(menu, inventory)
        elif choice == "2":
            generate_report()
            print("Report generated")
        elif choice == "3":
            break
        else:
            print("Invalid")

# Run program
main()
