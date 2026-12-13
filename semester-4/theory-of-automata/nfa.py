string = "10101"  # Input string
array = [[1, 0], [2, 0], [2, 3], [4, 3], [5, 4]]  # Transition table
state = 0  # Initial state
for i in string:
    state = array[int(i)][state]
if state == 4:
    print("Accepted")
else:
    print("Rejected")

# Output: Accepted
