#include <iostream>
#include <cmath>
#include <string>
#include <map>
#include <iomanip>

using namespace std;

// Function to solve dividing function recurrences using Master Theorem
void solveMasterTheorem(int a, int b, string f_n) {
    double log_ab = log(a) / log(b);
    
    cout << "\nApplying Master Theorem:\n";
    cout << "T(n) = " << a << "T(n/" << b << ") + " << f_n << "\n";
    cout << "log_b(a) = log_" << b << "(" << a << ") ≈ " << log_ab << "\n\n";
    
    // Determine which case applies
    if (f_n.find("n^") != string::npos) {
        double k = stod(f_n.substr(f_n.find("^") + 1));
        
        cout << "Comparing log_b(a) = " << log_ab << " with k = " << k << "\n";
        
        if (abs(log_ab - k) < 0.0001) { // Case 2: log_b(a) == k
            cout << "Case 2: log_b(a) == k\n";
            cout << "Result: T(n) = Θ(n^" << k << " log n)\n";
        } else if (log_ab > k) { // Case 1: log_b(a) > k
            cout << "Case 1: log_b(a) > k\n";
            cout << "Result: T(n) = Θ(n^log_" << b << "(" << a << "))\n";
        } else { // Case 3: log_b(a) < k
            cout << "Case 3: log_b(a) < k\n";
            cout << "Result: T(n) = Θ(" << f_n << ")\n";
        }
    } else if (f_n == "log n" || f_n == "ln n") {
        if (abs(log_ab - 0) < 0.0001) { // log_b(a) == 0
            cout << "Case 2: log_b(a) == 0\n";
            cout << "Result: T(n) = Θ(log n)\n";
        } else {
            cout << "Case 1: log_b(a) > 0\n";
            cout << "Result: T(n) = Θ(n^log_" << b << "(" << a << "))\n";
        }
    } else {
        cout << "Unable to apply standard Master Theorem to this form.\n";
        cout << "Consider using Extended Master Theorem or another method.\n";
    }
}

// Function to solve decreasing function recurrences
void solveDecreasingFunction(int a, int b, string f_n) {
    cout << "\nSolving decreasing function recurrence:\n";
    cout << "T(n) = " << a << "T(n - " << b << ") + " << f_n << "\n";
    
    if (a == 1) {
        if (f_n == "1") {
            cout << "Result: T(n) = Θ(n)\n";
        } else if (f_n.find("n^") != string::npos) {
            double k = stod(f_n.substr(f_n.find("^") + 1));
            cout << "Result: T(n) = Θ(n^" << (k + 1) << ")\n";
        } else if (f_n == "log n" || f_n == "ln n") {
            cout << "Result: T(n) = Θ(n log n)\n";
        } else {
            cout << "Result: T(n) = Θ(n * " << f_n << ")\n";
        }
    } else {
        cout << "For a > 1, the solution is typically exponential.\n";
        cout << "Result: T(n) = Θ(" << a << "^(n/" << b << ") * poly(n))\n";
    }
}

// Function to handle different subproblem sizes
void solveDifferentSubproblems(double b1, double b2, string f_n) {
    cout << "\nSolving recurrence with different subproblem sizes:\n";
    cout << "T(n) = T(n/" << b1 << ") + T(n/" << b2 << ") + " << f_n << "\n";
    
    // This is a simplified approximation approach
    double alpha = max(1.0/b1, 1.0/b2);
    
    if (f_n.find("n^") != string::npos) {
        double k = stod(f_n.substr(f_n.find("^") + 1));
        
        if (k > 0 && alpha < 1) {
            if (abs(log(alpha) / log(1.0/alpha) + k) < 0.0001) {
                cout << "Approximate result: T(n) = Θ(n^" << k << " log n)\n";
            } else if (k > -log(alpha) / log(1.0/alpha)) {
                cout << "Approximate result: T(n) = Θ(" << f_n << ")\n";
            } else {
                cout << "Approximate result: T(n) = Θ(n^" << (-log(alpha)/log(1.0/alpha)) << ")\n";
            }
        } else {
            cout << "Approximate result: T(n) = Θ(n^" << (-log(alpha)/log(1.0/alpha)) << ")\n";
        }
    } else {
        cout << "Approximate result: T(n) = Θ(n^" << (-log(alpha)/log(1.0/alpha)) << ")\n";
    }
}

int main() {
    cout << "=== Recurrence Solver ===\n";
    cout << "1. Dividing function (subproblems of same size)\n";
    cout << "2. Dividing function (subproblems of different sizes)\n";
    cout << "3. Decreasing function\n";
    cout << "Enter your choice (1-3): ";
    
    int choice;
    cin >> choice;
    
    if (choice == 1) {
        int a, b;
        string f_n;
        
        cout << "Enter number of subproblems (a): ";
        cin >> a;
        cout << "Enter size divisor (b): ";
        cin >> b;
        cout << "Enter work function f(n) (e.g., n^2, log n, n, 1): ";
        cin.ignore();
        getline(cin, f_n);
        
        solveMasterTheorem(a, b, f_n);
    } 
    else if (choice == 2) {
        double b1, b2;
        string f_n;
        
        cout << "Enter first size divisor (b): ";
        cin >> b1;
        cout << "Enter second size divisor (b'): ";
        cin >> b2;
        cout << "Enter work function f(n) (e.g., n^2, log n, n, 1): ";
        cin.ignore();
        getline(cin, f_n);
        
        solveDifferentSubproblems(b1, b2, f_n);
    } 
    else if (choice == 3) {
        int a, b;
        string f_n;
        
        cout << "Enter coefficient (a): ";
        cin >> a;
        cout << "Enter decrement (b): ";
        cin >> b;
        cout << "Enter work function f(n) (e.g., n^2, log n, n, 1): ";
        cin.ignore();
        getline(cin, f_n);
        
        solveDecreasingFunction(a, b, f_n);
    } 
    else {
        cout << "Invalid choice!\n";
    }
    
    return 0;
}