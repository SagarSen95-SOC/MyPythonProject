# Today I am going to be learning about inouts in Python

name= input("Enter your name:")
age = input("Enter your age:")

print(f"Hello {name}")
print(f"I am {age} years old")

# Note: The input is always string data type
# Now I am going to be doing math with the input function
#   There are 2 ways in which we can do the math
# The first type -
age = input("Enter your age:")

# Since the above information is in string data type, The addition does
# not happen, Hence we will convert it into an integer
age = int(age)
age = age + 1
print(f"I am {age} years old")

# The easier way is to just add the int before the input
age = int(input("Enter your age:"))
age = age + 1
print(f"I am {age} years old")
