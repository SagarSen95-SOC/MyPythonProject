# typecasting = The process of converting a one value type to another, For example
 # Strings can be converted to float, integers can be converted to float or string vice versa
from os import name

Name = "Sagar Sen"
Age = 32
Cgpa = 5.97
Student = False

# type for data is determined using
type(name)
print(type(name))
print(type(Age))
print(type(Cgpa))
print(type(Student))

# Now we want to convert  the integer to a float(explicit conversion)
age = float(Age)
print(age)

# Now we will convert my Cgpa to an integer
cgpa = int(Cgpa)
print(cgpa)

# We will convert value into a string
student = str(Student)
print(student)
print(type(student))

# We will convert the variable/value to a boolean value
age = bool(Age)
print(age)

# All the above are examples of explicit typecasting where we have manually converted the
#    value of variable into another data type

# Now we will look into implicit typecasting where a value or a variable is converted
#    into another data type automatically
# For EXAMPLE,

car_price = 123456
car_distance = 5005.5

car_price = car_price / car_distance
print(car_price)
print(type(car_price))