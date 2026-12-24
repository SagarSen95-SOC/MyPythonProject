#Variables = A container that stores data. It stores the data in particular data type
#            such as integers,string, boolean or float

# STRINGS
first_name = "Sagar"
food = "Biryani"
email = "sagar.sen95@gmail.com"

# We will use f-string in this which is a form of formatting

print(f"Hello {first_name}")
print(f"I Like {food}")
print(f"My email is {email}")

#Integers
age = 32
quantity = 4
num_family_member = 4
print(f"I am {age} years old")
print(f"I will be buying {quantity} quantities of Biryani")
print(f"I have {num_family_member} members in my family")

# Float
shoe_size = 8.5
cgpa = 5.97
height = 177.8

print(f"I wear {shoe_size} size shoes")
print(f"My cgpa was {cgpa} in my Bachelors")
print(f"My Height is {height}cm")

# Boolean
graduate = True

print(f"Am I a Graduate?: {graduate}")

# Using of if statement with Boolean
for_sale = True
is_online = False

if for_sale:
    print("This item is for sale")
else:
    print("This item is out of stock")

if is_online:
     print("I am Online")
else:
     print("I am Offline")