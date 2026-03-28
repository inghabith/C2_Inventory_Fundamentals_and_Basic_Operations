# ============================================================
# INVENTORY PRODUCT RECORD
# ============================================================

# --- STEP 1: Request the product name ---
# The user enters the name of the product as a text string.
# No validation is needed here since any text is acceptable.
product_name = input("Enter the product name:               ")

# --- STEP 2: Request and validate the quantity ---
# The quantity must be a positive whole number (integer).
# The loop keeps running until the user enters a valid value.
product_quantity = 0
while product_quantity <= 0:
    try:
        # int() converts the user's input from text to integer
        product_quantity = int(input("Enter the quantity of the product:     "))
        if product_quantity <= 0:
            print()
            print("Error, please enter a positive integer value.")
    except ValueError:
        # This block runs if the user types something that cannot be converted to an integer (e.g. "abc")
        print()
        print("Error, please enter a positive integer value.")

# --- STEP 3: Request and validate the unit price ---
# The price must be a positive decimal number (float).
# The loop keeps running until the user enters a valid value.
product_price = 0.0
while product_price <= 0:
    try:
        # float() converts the user's input from text to a decimal number
        product_price = float(input("Enter the unit price of the product:   "))
        if product_price <= 0:
            print()
            print("Error, please enter a positive value.")
    except ValueError:
        # This block runs if the user types something that cannot be converted to a float (e.g. "abc")
        print()
        print("Error, please enter a positive value.")

# --- STEP 4: Calculate the total cost ---
# This operation only runs after both inputs have been validated.
# total = unit price multiplied by quantity sold
total = product_price * product_quantity

# --- STEP 5: Display the results ---
# All the information is printed in a single formatted line
# using an f-string to insert the variable values directly.
print()
print("=" * 60)
print(f"Product: {product_name} | Price: {product_price} | Quantity: {product_quantity} | Total: {total}")
print("=" * 60)

# ============================================================
# PROGRAM SUMMARY:
# This program asks the user for three pieces of information:
# the product name (string), the quantity sold (int), and the
# unit price (float). It validates that the numeric inputs are
# positive values using while loops and try/except blocks.
# Once all data is confirmed valid, it calculates the total
# cost (price * quantity) and displays everything clearly
# in the console in a single formatted line.
# ============================================================
