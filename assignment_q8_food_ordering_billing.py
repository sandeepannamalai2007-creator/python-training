# Q8 - Food Ordering and Billing
total = 0
items = 0

while True:
    choice = int(input())

    if choice == 5:
        break
    elif choice == 1:
        total += 120
    elif choice == 2:
        total += 250
    elif choice == 3:
        total += 100
    elif choice == 4:
        total += 80
    else:
        continue

    items += 1

discount = 0
if total > 500:
    discount = total * 0.10

print("Total Items:", items)
print("Total Bill:", total)
print("Discount:", int(discount))
print("Final Bill:", int(total - discount))
