import math

def advanced_master_theorem(a, b, k, p, recurrence_type='divide_conquer'):
    """
    Solves recurrence relations using various methods:
    - Divide and conquer (single a/b case)
    - Decreasing function recurrences
    - Multiple a/b cases with deepest/shallowest analysis
    """
    if recurrence_type == 'divide_conquer':
        log_b_a = math.log(a, b) if b > 1 else 0
        
        if a > b**k:
            return f"Θ(n^{log_b_a:.3f})"
        elif a == b**k:
            if p > -1:
                return f"Θ(n^{log_b_a:.3f} (log n)^{p+1:.3f})"
            elif p == -1:
                return f"Θ(n^{log_b_a:.3f} log log n)"
            else:
                return f"Θ(n^{log_b_a:.3f})"
        else:
            if p >= 0:
                return f"Θ(n^{k:.3f} (log n)^{p:.3f})"
            else:
                return f"Θ(n^{k:.3f})"
    
    elif recurrence_type == 'decreasing':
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
    
    elif recurrence_type == 'multiple_ab':
        # Handle multiple a/b cases with deepest/shallowest analysis
        return analyze_multiple_ab(a_values, b_values, k, p)

def analyze_multiple_ab(a_values, b_values, k, p):
    """Analyze recurrences with multiple a/b cases using deepest/shallowest method"""
    results = []
    for a, b in zip(a_values, b_values):
        log_b_a = math.log(a, b) if b > 1 else 0
        results.append((log_b_a, a, b))
    
    # Find deepest and shallowest branches
    deepest = max(results, key=lambda x: x[0])
    shallowest = min(results, key=lambda x: x[0])
    
    d_log, d_a, d_b = deepest
    s_log, s_a, s_b = shallowest
    
    # Determine overall complexity
    if d_a > d_b**k:
        return f"Θ(n^{d_log:.3f}) (dominated by deepest branch T(n) = {d_a}T(n/{d_b}))"
    elif s_a < s_b**k:
        if p >= 0:
            return f"Θ(n^{k:.3f} (log n)^{p:.3f}) (dominated by non-recursive part)"
        else:
            return f"Θ(n^{k:.3f}) (dominated by non-recursive part)"
    else:
        # Mixed case - need to analyze further
        if p > -1:
            return f"Θ(n^{d_log:.3f} (log n)^{p+1:.3f}) (balanced between branches)"
        elif p == -1:
            return f"Θ(n^{d_log:.3f} log log n) (balanced between branches)"
        else:
            return f"Θ(n^{d_log:.3f}) (balanced between branches)"

def get_user_input():
    """Get all necessary input from user with validation"""
    while True:
        try:
            print("\nSelect recurrence type:")
            print("1. Standard divide and conquer (single a/b)")
            print("2. Decreasing function")
            print("3. Multiple a/b cases (deepest/shallowest analysis)")
            choice = input("Your choice (1-3): ")
            
            if choice == '1':
                a = float(input("Enter a (number of subproblems, >0): "))
                if a <= 0: raise ValueError("a must be positive")
                b = float(input("Enter b (division factor, >1): "))
                if b <= 1: raise ValueError("b must be >1")
                k = float(input("Enter k (exponent in non-recursive part): "))
                p = float(input("Enter p (log exponent in non-recursive part): "))
                return a, b, k, p, 'divide_conquer'
            
            elif choice == '2':
                c = float(input("Enter c (decrement amount, >0): "))
                if c <= 0: raise ValueError("c must be positive")
                k = float(input("Enter k (exponent in non-recursive part): "))
                p = float(input("Enter p (log exponent in non-recursive part): "))
                return 1, 1, k, p, 'decreasing'
            
            elif choice == '3':
                num_cases = int(input("How many different a/b cases? (2-5): "))
                if not 2 <= num_cases <= 5:
                    raise ValueError("Please enter between 2-5 cases")
                
                a_values = []
                b_values = []
                for i in range(num_cases):
                    print(f"\nCase {i+1}:")
                    a = float(input(f"Enter a{i+1} (number of subproblems, >0): "))
                    if a <= 0: raise ValueError("a must be positive")
                    b = float(input(f"Enter b{i+1} (division factor, >1): "))
                    if b <= 1: raise ValueError("b must be >1")
                    a_values.append(a)
                    b_values.append(b)
                
                k = float(input("\nEnter k (exponent in non-recursive part): "))
                p = float(input("Enter p (log exponent in non-recursive part): "))
                return (a_values, b_values, k, p, 'multiple_ab')
            
            else:
                print("Invalid choice. Please try again.")
                
        except ValueError as e:
            print(f"Invalid input: {e}. Please try again.")

def main():
    print("Master Theorem Calculator")
    print("------------------------")
    print("Supports:")
    print("- Standard divide-and-conquer")
    print("- Decreasing functions")
    print("- Multiple recursive cases with deepest/shallowest analysis")
    
    while True:
        user_input = get_user_input()
        
        if user_input[-1] == 'multiple_ab':
            a_values, b_values, k, p, typ = user_input
            result = analyze_multiple_ab(a_values, b_values, k, p)
            
            print("\nRecurrence relation with multiple cases:")
            for a, b in zip(a_values, b_values):
                print(f"T(n) = {a}T(n/{b}) + ...")
            print(f"+ Θ(n^{k} (log n)^{p})")
            
        else:
            a, b, k, p, typ = user_input
            result = advanced_master_theorem(a, b, k, p, typ)
            
            print("\nRecurrence relation:")
            if typ == 'divide_conquer':
                print(f"T(n) = {a}T(n/{b}) + Θ(n^{k} (log n)^{p})")
            elif typ == 'decreasing':
                print(f"T(n) = T(n-c) + Θ(n^{k} (log n)^{p})")
        
        print("\nSolution:")
        print(result)
        
        again = input("\nAnalyze another recurrence? (y/n): ").lower()
        if again != 'y':
            break

if __name__ == "__main__":
    main()