
# SkillRev Week 2 - Day 1
# Billing Program

print("===== BILLING SYSTEM =====")

product_name = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

subtotal = price * quantity

discount_percentage = float(input("Enter discount percentage: "))

discount = subtotal * discount_percentage / 100

final_amount = subtotal - discount

print("\n===== BILL SUMMARY =====")
print(f"Product Name: {product_name}")
print(f"Price: Rs. {price:.2f}")
print(f"Quantity: {quantity}")
print(f"Subtotal: Rs. {subtotal:.2f}")
print(f"Discount: Rs. {discount:.2f}")
print(f"Final Amount: Rs. {final_amount:.2f}")
