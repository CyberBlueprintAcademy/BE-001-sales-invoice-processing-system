company_name = "CBA Technologies"
invoice_number = "INV-002"
customer_name = "Daniel Williams"
product_name = "External SSD"
unit_price = 45000.00
quantity = 4
discount_percentage = 15
simulated_tax = 7.5
amount_paid = 150000.00
subtotal = unit_price * quantity
discount_amount = subtotal * discount_percentage / 100
discounted_total = subtotal - discount_amount
simulated_tax_amount = discounted_total * simulated_tax / 100
grand_total = discounted_total + simulated_tax_amount
remaining_balance = grand_total - amount_paid
payment_status = amount_paid >= grand_total
title = "Sales Invoice"
greetings = "Thank you for your purchase"
print("=" * 40)
print(f"Company name: {company_name}")
print(f"Title: {title}")
print("-" * 40)
print(f"Invoice number: {invoice_number}")
print(f"Customer name: {customer_name}")
print("-" * 40)
print(f"Product name: {product_name}")
print(f"Unit price: NGN {unit_price:,.2f}")
print(f"Quantity: {quantity}")
print("-" * 40)
print(f"Amount paid: NGN {amount_paid:,.2f}")
print(f"Subtotal: NGN {subtotal:,.2f}")
print(f"Discount amount ({discount_percentage}%): NGN {discount_amount:,.2f}")
print(f"Discounted total: NGN {discounted_total:,.2f}")
print(f"Simulated tax amount ({simulated_tax}%): NGN {simulated_tax_amount:,.2f}")
print("-" * 40)
print(f"Grand total: NGN {grand_total:,.2f}")
print(f"Remaining balance: NGN {remaining_balance:,.2f}")
print(f"Payment status: {payment_status}")
print("=" * 40)
print(f"Greetings: {greetings}")