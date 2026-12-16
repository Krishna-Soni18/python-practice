print("===================================")
print("       FOOD ORDERING SYSTEM")
print("===================================")

customer_name = input("Enter customer name: ")

print("\n----------- MENU -----------")
print("1. Pizza        - ₹200")
print("2. Burger       - ₹120")
print("3. Sandwich     - ₹80")
print("4. French Fries - ₹100")
print("5. Checkout")
print("----------------------------")

total = 0
order_items = []

while True:
    choice = int(input("\nEnter your choice (1-5): "))

    if choice == 5:
        break

    if choice == 1:
        item = "Pizza"
        price = 200

    elif choice == 2:
        item = "Burger"
        price = 120

    elif choice == 3:
        item = "Sandwich"
        price = 80

    elif choice == 4:
        item = "French Fries"
        price = 100

    else:
        print("Invalid choice!")
        continue

    quantity = int(input("Enter quantity: "))

    item_total = price * quantity
    total = total + item_total

    order_items.append((item, quantity, item_total))

    print(item, "added to your order!")
    print("Item total: ₹", item_total)


# Discount
if total >= 500:
    discount = total * 0.10
else:
    discount = 0

after_discount = total - discount

# GST
gst = after_discount * 0.05

final_amount = after_discount + gst


# Final Receipt
print("\n===================================")
print("           FINAL RECEIPT")
print("===================================")

print("Customer:", customer_name)

print("\nItems Ordered:")

for item, quantity, item_total in order_items:
    print(item, "x", quantity, "= ₹", item_total)

print("-----------------------------------")
print("Subtotal:       ₹", total)
print("Discount:       ₹", discount)
print("After Discount: ₹", after_discount)
print("GST (5%):       ₹", gst)
print("-----------------------------------")
print("FINAL AMOUNT:    ₹", final_amount)
print("===================================")

print("Thank you for ordering,", customer_name + "!")
