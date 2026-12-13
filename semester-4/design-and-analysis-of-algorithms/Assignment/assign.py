import math

def divide_and_conquer(a, b, k, p):
    log_b_a = math.log(a, b)
    if k < log_b_a:  
        return f"Θ(n^{log_b_a:.3f})"
    
    elif k == log_b_a:  
        if p > -1:
            return f"Θ(n^{k:.3f} (log n)^{p+1:.3f})"
        elif p == -1:
            return f"Θ(n^{k:.3f} log log n)"
        else:
            return f"Θ(n^{k:.3f})"
    
    else:  
        if p >= 0:
            return f"Θ(n^{k:.3f} (log n)^{p:.3f})"
        else:
            return f"Θ(n^{k:.3f})"

def multiple_sizes_max(a1, b1, a2, b2, k, p):
    log1 = math.log(a1, b1)
    log2 = math.log(a2, b2)
    d_log = max(log1, log2)

    if k < d_log:  
        return f"Θ(n^{d_log:.3f})"
    elif k == d_log:  
        if p > -1:
            return f"Θ(n^{k:.3f} (log n)^{p+1:.3f})"
        elif p == -1:
            return f"Θ(n^{k:.3f} log log n)"
        else:
            return f"Θ(n^{k:.3f})"
    else:  
        if p >= 0:
            return f"Θ(n^{k:.3f} (log n)^{p:.3f})"
        else:
            return f"Θ(n^{k:.3f})"

def multiple_sizes_akra_bazzi(a1, b1, a2, b2, k, p):
    def f(x):
        return a1 * (b1 ** -x) + a2 * (b2 ** -x) - 1

    low, high = 0.0, 10.0  
    for _ in range(100):  
        mid = (low + high) / 2
        if f(mid) > 0:
            low = mid
        else:
            high = mid

    x = (low + high) / 2

    if k < x:
        return f"Θ(n^{x:.3f})"
    elif abs(k - x) < 1e-7:  
        if p > -1:
            return f"Θ(n^{k:.3f} (log n)^{p+1:.3f})"
        elif p == -1:
            return f"Θ(n^{k:.3f} log log n)"
        else:
            return f"Θ(n^{k:.3f})"
    else:
        if p >= 0:
            return f"Θ(n^{k:.3f} (log n)^{p:.3f})"
        else:
            return f"Θ(n^{k:.3f})"

def decreasing_recurrence(a, b, k, p):
    if k > 0:
        if p > 0:
            return f"Θ(n^{k+1:.3f} (log n)^{p:.3f})"
        elif p == 0:
            return f"Θ(n^{k+1:.3f})"
        else:
            return f"Θ(n^{k+1:.3f})"
    elif k == 0:
        if p > -1:
            return f"Θ(n (log n)^{p+1:.3f})"
        elif p == -1:
            return f"Θ(n log log n)"
        else:
            return f"Θ(n)"
    else:
        if p >= 0:
            return f"Θ((log n)^{p+1:.3f})"
        else:
            return f"Θ(1)"

def get_user_input():
    while True:
        try:
            print("\nSelect recurrence type:")
            print("1. Standard divide and conquer: T(n) = aT(n/b) + f(n)")
            print("2. Subproblems of different sizes: T(n) = a1T(n/b1) + a2T(n/b2) + f(n)")
            print("3. Decreasing function: T(n) = aT(n - b) + f(n)")
            choice = input("Your choice (1-3): ")

            if choice == '1':
                # while True:
                    a = float(input("Enter a (number of subproblems, >0): "))
                    # if a > 0:
                    #     break
                    # print("a must be greater than 0.")
                # while True:
                    b = float(input("Enter b (division factor, >1): "))
                    # if b > 1:
                    #     break
                    # print("b must be greater than 1.")
                    k = float(input("Enter k (exponent in f(n) = n^k): "))
                    p = float(input("Enter p (log exponent in f(n) = (log n)^p): "))
                    return ('divide', a, b, k, p)

            elif choice == '2':
                while True:
                    a1 = float(input("Enter a1 (number of subproblems 1, >0): "))
                    if a1 > 0:
                        break
                    print("a1 must be greater than 0.")
                while True:
                    b1 = float(input("Enter b1 (division factor 1, >1): "))
                    if b1 > 1:
                        break
                    print("b1 must be greater than 1.")
                while True:
                    a2 = float(input("Enter a2 (number of subproblems 2, >0): "))
                    if a2 > 0:
                        break
                    print("a2 must be greater than 0.")
                while True:
                    b2 = float(input("Enter b2 (division factor 2, >1): "))
                    if b2 > 1:
                        break
                    print("b2 must be greater than 1.")
                k = float(input("Enter k (exponent in f(n) = n^k): "))
                p = float(input("Enter p (log exponent in f(n) = (log n)^p): "))
                
                print("Choose method to solve recurrence with multiple subproblem sizes:")
                print("1. Max Method (simpler approximation)")
                print("2. Akra-Bazzi Method (more accurate)")
                method_choice = input("Enter choice (1 or 2): ").strip()
                if method_choice == '1':
                    method = 'max'
                elif method_choice == '2':
                    method = 'akra'
                else:
                    print("Invalid choice. Defaulting to Max Method.")
                    method = 'max'
                
                return ('multi', a1, b1, a2, b2, k, p, method)

            elif choice == '3':
                while True:
                    a = float(input("Enter a (number of recursive calls, >0): "))
                    if a > 0:
                        break
                    print("a must be greater than 0.")
                while True:
                    b = float(input("Enter b (decrement size, >0): "))
                    if b > 0:
                        break
                    print("b must be greater than 0.")
                k = float(input("Enter k (exponent in f(n) = n^k): "))
                p = float(input("Enter p (log exponent in f(n) = (log n)^p): "))
                return ('decrease', a, b, k, p)

            else:
                print("Invalid choice. Please enter 1, 2, or 3.")

        except ValueError as e:
            print(f"Invalid input: {e}. Try again.")

def main():
    print("Master Theorem Recurrence Solver")
    print("--------------------------------")

    while True:
        user_input = get_user_input()
        print("\nRecurrence Relation:")

        if user_input[0] == 'divide':
            _, a, b, k, p = user_input
            print(f"T(n) = {a}T(n/{b}) + Θ(n^{k}(log n)^{p})")
            print("Solution:")
            print(divide_and_conquer(a, b, k, p))

        elif user_input[0] == 'multi':
            _, a1, b1, a2, b2, k, p, method = user_input
            print(f"T(n) = {a1}T(n/{b1}) + {a2}T(n/{b2}) + Θ(n^{k}(log n)^{p})")
            print("Solution:")
            if method == 'akra':
                print("→ Using Akra-Bazzi Method")
                print(multiple_sizes_akra_bazzi(a1, b1, a2, b2, k, p))
            else:
                print("→ Using Max Method")
                print(multiple_sizes_max(a1, b1, a2, b2, k, p))

        elif user_input[0] == 'decrease':
            _, a, b, k, p = user_input
            print(f"T(n) = {a}T(n - {b}) + Θ(n^{k}(log n)^{p})")
            print("Solution:")
            print(decreasing_recurrence(a, b, k, p))

        again = input("\nDo you want to solve another recurrence? (y/n): ").lower()
        if again != 'y':
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
