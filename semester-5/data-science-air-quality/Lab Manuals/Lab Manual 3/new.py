# start = int(input("Enter a number for start point: "))
# stop = int(input("Enter a number for stop point: "))
# step = int(input("Enter a number as a step in counting: "))
# for i in range(start, stop, step):
#     print(i)


total =0
count =0
while True:
    num = int(input("Enter a number to add to total (0 to stop): "))
    if num == 0:
        break
    total += num
    count += 1
print("Total:", total)
print("Count of numbers entered:", count)