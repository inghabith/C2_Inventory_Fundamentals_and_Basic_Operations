# Request product data from the user
product_name = input("Enter the product name:               ")

# Request and validate the quantity (must be a positive integer)
product_quantity = 0
while product_quantity <= 0:
    try:
        product_quantity = int(input("Enter the quantity of the product:     "))
        if product_quantity <= 0:
            print()
            print("Error, please enter a positive integer value.")
    except ValueError:
        print()
        print("Error, please enter a positive integer value.")

# Request and validate the price (must be a positive float)
product_price = 0.0
while product_price <= 0:
    try:
        product_price = float(input("Enter the unit price of the product:   "))
        if product_price <= 0:
            print()
            print("Error, please enter a positive value.")
    except ValueError:
        print()
        print("Error, please enter a positive value.")

# Calculate the total cost after validating the input data
total = product_price * product_quantity

# Display the results in a single formatted line
print()
print("=" * 60)
print(f"Product: {product_name} | Price: {product_price} | Quantity: {product_quantity} | Total: {total}")
print("=" * 60)

# This program asks the user for a product name, quantity, and unit price.
# It validates that the numeric inputs are positive values.
# Then it calculates the total cost (price * quantity) and displays
# all the information clearly in the console.