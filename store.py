
items = int(input("Enter the number of items you are buying: "))
if items < 10:
    price_per_item = 12
elif items>=10 and items<99:
    price_per_item = 10
else:
    price_per_item = 7
total_cost = items * price_per_item


print(f"You are buying {items} items.")
print(f"Total cost is Rs {total_cost}.")

