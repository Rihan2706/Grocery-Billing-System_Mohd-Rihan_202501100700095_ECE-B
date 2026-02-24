#Grocery-Billing-System_Mohd Rihan_202501100700095_ECE B
#Grocery Store Billing System Using Python

print("Enter the number of items you want to purchase (Upto 5 items): " )
num_items = int(input())
if(num_items > 5):
    print("You can only purchase up to 5 items.")
    num_items = 5
total_cost = 0
for i in range(num_items):
    print("Enter the price of item", i+1, ": ")
    item_price = float(input())
    print("Enter quantity of item", i+1, ": ")
    quantity = int(input())
    total_cost += item_price * quantity
if(total_cost > 100):
    print("Original total cost is: $", total_cost)
    print("You are eligible for a 10% discount.")
    total_cost *= 0.9
    print("The discounted total cost of your purchase is: $", total_cost)
else:
    print("Original total cost is: $", total_cost)
    print("You are not eligible for a discount.")
    print("The total cost of your purchase is: $", total_cost)
