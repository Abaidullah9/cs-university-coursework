def is_palindrome(input_str):
    stack = []
    length = len(input_str)
    for i in range(length // 2):
        stack.append(input_str[i])
    if length % 2 == 0:
        start_idx = length // 2
    else:
        start_idx = (length // 2) + 1
    for i in range(start_idx, length):
        if not stack:
            return False
        if stack.pop() != input_str[i]:
            return False
    return True
input_string = input("Enter a string to check if it's a palindrome (a and b only): ")
input_string = input_string.strip().lower()
has_invalid_chars = any(c not in {'a', 'b'} for c in input_string)
if has_invalid_chars:
    print("Invalid input: string must contain only 'a' and 'b'")
else:
    if is_palindrome(input_string):
        print(f"'{input_string}' is a palindrome!")
    else:
        print(f"'{input_string}' is NOT a palindrome.")