# 2. Algorithm to find the velocity of a moving object (Hint: 𝑣 =𝑑/𝑡)
def velocity( num1, num2):
    return num1/num2

num1 =float(input("Enter Distance: "))
num2 = float(input('Enter Time: '))
result = velocity(num1, num2)
print("The velocity of a moving object is",result)