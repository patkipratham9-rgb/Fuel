fuel_type=str(input("Enter fuel Type:"))
quantity=float(input("Enter Volume:"))
price=float(input("Enter the price of fuel (Per litre):"))
fuel_cost=quantity * price

print(" -- Fuel Bill -- ")
print("Fuel Type: ", fuel_type)
print("Quantity: ", quantity)
print("Price: ", price)
print("Total cost: ", fuel_cost)