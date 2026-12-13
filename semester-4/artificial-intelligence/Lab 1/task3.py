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