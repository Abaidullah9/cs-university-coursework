
print(10+5)
print(10-5)
print(10*5)
print(10**5)
print(10/5)
print(25%5)
print(25/5)
print(25//5)
print(2 * 60 + 30)
print(2 * (60 + 30))
print(43 + 60 + 16 + 41)
print(type(0))
print(type(-5))
print(type(3.1415))
print(type("Hello World!"))
print(type(6/2))
print(float(2))
print(int(3.1415))
print(int('1'))
#print(int('A'))
print(str('1'))
print(str('4.5'))
print(type(True))
print(bool(1))
print('Hello World!')
username = input("Enter username:")
print("Username in lower case: " + username.lower())
print("Username in upper case: " + username.upper())

var = 1
print(var)

x = 43 + 60 + 16 + 41
print(x)

y = (3 + 2) * 2
print(y)

z = x + y
print(z)

a = "Hello, World!"
print(len(a))

import sys
print(sys.version)

print("This will be printed")
# frint("This will cause an error")  # This line will cause an error because 'frint' is not a valid function
print("This will NOT be printed")

# Explanation:
total_min = 43 + 42 + 57  # Total length of albums in minutes
total_hours = total_min / 60  # Total length of albums in hours
print(total_min)
print(total_hours)

# Explanation:

x = 10
y = 5
print(x < y)

x = 5
y = 3
print(x > y)

x = 20
y = 20
print(x == y)

x = 15
y = 35
print(x != y)

x = 5
y = 3
print(x >= y)

x = 10
y = 5
print(x <= y)

x = 5
print(x > 3 and x < 10)

x = 5
print(x > 3 or x < 4)

x = 5
print(not(x > 3 and x < 10))

my_string = "Hello"
substring = my_string[0:2]
print(substring)

name = "Michael Jackson"
print(name.find('el'))

name = "Michael Jackson"
print(name[2])

my_string = "This is a mountain!"
new_string = my_string.replace("This", "It")
print(my_string)
print(new_string)





# 1. Algorithm to add two numbers
def add( a, b):
    return int(a+b)
num1 =int(input("Enter a number: "))
num2 = int(input('Enter another number: '))
print("THE SUM IS",add(num1, num2))

# 2. Algorithm to find the velocity of a moving object (Hint: 𝑣 =𝑑/𝑡)
def velocity( num1, num2):
    return num1/num2

num1 =float(input("Enter Distance: "))
num2 = float(input('Enter Time: '))
result = velocity(num1, num2)
print("The velocity of a moving object is",result)

# 3. Algorithm to check positive or negative numbers.
def check_positive_or_negative_number(num):
    if num > 0:
        return "Positive"
    elif num == 0:
        return "Zero"
    else:
        return "Negative"

num = int(input("Enter a number: "))
result = check_positive_or_negative_number(num)
print("The number is", result)

# 4.Algorithm to find the volume of a cylinder (Hint: 𝑉 =𝜋𝑟2ℎ). 
def cylinder_volume(radius, height):
    return 3.142 * radius * radius * height
radius = float(input("Enter the radius of the cylinder: "))
height = float(input("Enter the height of the cylinder: "))
result = cylinder_volume(radius, height)
print("The volume of the cylinder is", result)

# 5.Algorithm to calculate sales tax on an item sold (Hint: 𝑆𝑎𝑙𝑒𝑠 𝑇𝑎𝑥 =𝑐𝑜𝑠𝑡 𝑜𝑓 𝑖𝑡𝑒𝑚 × 𝑠𝑎𝑙𝑒𝑠 𝑡𝑎𝑥 𝑟𝑎𝑡𝑒 )
def calculate_sales_tax(cost_of_item, sales_tax_rate):
    return cost_of_item * sales_tax_rate
cost_of_item = float(input("Enter the cost of the item: "))
sales_tax_rate = float(input("Enter the sales tax rate: "))
result = calculate_sales_tax(cost_of_item, sales_tax_rate)
print("The sales tax on the item is", result)

#  6. Algorithm to calculate the grade of each student. 
def calculate_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
score = int(input("Enter the score of the student: "))
result = calculate_grade(score)
print("The grade of the student is", result)
