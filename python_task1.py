# Beckett Pizza Plaza 4-for-3 Offer

print("Beckett Pizza Plaza 4-for-3 Offer")
print("=================================\n")

prices = []
pizza_number = 1

# Input loop with validation
while len(prices) < 4:
    try:
        price = float(input(f"Enter Price of Pizza #{pizza_number}: "))
        if price <= 0:
            print("Please enter a valid price!")
        else:
            prices.append(price)
            pizza_number += 1
    except ValueError:
        print("Please enter a valid price!")

# Calculate total and discount
original_total = sum(prices)
free_pizza = min(prices)
final_total = original_total - free_pizza

discount_percentage = (free_pizza / original_total) * 100

# Output result
print(f"\nOrder Total is £{final_total:.2f}, "
      f"a fabulous discount of {round(discount_percentage)}%!")