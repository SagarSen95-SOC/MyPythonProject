# I will make a shopping cart program now with the help of the input function

item = input("What item would I be buying?:")
price = float(input("What is the price of the item?:"))
Quantity = int(input("How may do I need to get?:"))

# So Initially I did not typecast any datatype but as we can see
#  the price and the quantity are going be a float or an integer, So-

total = price * Quantity
print(f"I have bought {Quantity} of {item}")
print(f" My total is going to be: ₹{total}")