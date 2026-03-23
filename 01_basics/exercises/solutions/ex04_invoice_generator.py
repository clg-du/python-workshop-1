"""
Exercise 04: Invoice Generator - SOLUTION
=========================================
"""

# Constants
TAX_RATE = 0.25

# Print header and get customer name
print("=== Invoice Generator ===")
print()
customer_name = input("Enter customer name: ")

# Get 3 items with names and prices
item1_name = input("Enter item 1 name: ")
item1_price = float(input("Enter item 1 price: "))
item2_name = input("Enter item 2 name: ")
item2_price = float(input("Enter item 2 price: "))
item3_name = input("Enter item 3 name: ")
item3_price = float(input("Enter item 3 price: "))

# Calculate subtotal, tax, and total
subtotal = item1_price + item2_price + item3_price
tax = subtotal * TAX_RATE
total = subtotal + tax

# Print the formatted invoice
print()
print("=" * 40)
print(f"{'INVOICE':^40}")
print("=" * 40)
print(f"Customer: {customer_name}")
print()
print("Items:")
print(f"  {item1_name:<30}{'$' + f'{item1_price:.2f}':>8}")
print(f"  {item2_name:<30}{'$' + f'{item2_price:.2f}':>8}")
print(f"  {item3_name:<30}{'$' + f'{item3_price:.2f}':>8}")
print("-" * 40)
print(f"{'Subtotal:':<32}{'$' + f'{subtotal:.2f}':>8}")
print(f"{'Tax (25%):':<32}{'$' + f'{tax:.2f}':>8}")
print("-" * 40)
print(f"{'TOTAL:':<32}{'$' + f'{total:.2f}':>8}")
print("=" * 40)
