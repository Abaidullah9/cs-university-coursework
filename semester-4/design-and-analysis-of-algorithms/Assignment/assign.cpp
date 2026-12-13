#include <iostream>
#include <cmath>
#include <string>
#include <vector>
#include <algorithm>
#include <iomanip>
#include <sstream>
#include <map>

using namespace std;

// Function to parse f(n) expression
pair<string, double> parseFn(const string& f_n) {
    if (f_n == "1") return {"constant", 0};
    if (f_n == "n" || f_n == "n^1") return {"polynomial", 1};
    if (f_n == "log n" || f_n == "ln n") return {"logarithmic", 0};
    if (f_n.find("n^") != string::npos) {
        double k = stod(f_n.substr(f_n.find("^") + 1));
        return {"polynomial", k};
    }
    if (f_n.find("log^") != string::npos) {
        double k = stod(f_n.substr(f_n.find("^") + 1));
        return {"logpower", k};
    }
    if (f_n.find("^n") != string::npos) {
        double base = stod(f_n.substr(0, f_n.find("^")));
        return {"exponential", base};
    }
    return {"unknown", 0};
}

// Master Theorem solver with all cases
void solveMasterTheorem(int a, int b, const string& f_n) {
    double log_ab = log(a) / log(b);
    auto fn_info = parseFn(f_n);
    
    cout << "\nApplying Master Theorem:\n";
    cout << "T(n) = " << a << "T(n/" << b << ") + " << f_n << "\n";
    cout << "log_b(a) = log_" << b << "(" << a << ") ≈ " << log_ab << "\n\n";
    
    // Case 1: f(n) = O(n^{log_b(a) - ε}) for some ε > 0
    if (fn_info.first == "polynomial" && log_ab > fn_info.second + 1e-9) {
        cout << "Case 1: f(n) is polynomially smaller than n^log_b(a)\n";
        cout << "Result: T(n) = Θ(n^log_" << b << "(" << a << "))\n";
    }
    // Case 2: f(n) = Θ(n^{log_b(a)} log^k n)
    else if ((fn_info.first == "polynomial" && abs(log_ab - fn_info.second) < 1e-9) ||
             (fn_info.first == "logarithmic" && abs(log_ab - 0) < 1e-9)) {
        cout << "Case 2: f(n) = Θ(n^log_b(a) log^k n)\n";
        if (fn_info.first == "logarithmic") {
            cout << "Result: T(n) = Θ(log n)\n";
        } else {
            cout << "Result: T(n) = Θ(n^" << log_ab << " log n)\n";
        }
    }
    // Case 3: f(n) = Ω(n^{log_b(a) + ε}) and regularity condition
    else if (fn_info.first == "polynomial" && log_ab < fn_info.second - 1e-9) {
        cout << "Case 3: f(n) is polynomially larger than n^log_b(a)\n";
        cout << "Assuming regularity condition holds: af(n/b) ≤ cf(n) for some c < 1\n";
        cout << "Result: T(n) = Θ(" << f_n << ")\n";
    }
    // Extended cases for more complex f(n)
    else if (fn_info.first == "exponential") {
        if (a > pow(fn_info.second, log_b(a))) {
            cout << "Extended Case: a > " << fn_info.second << "^log_b(a)\n";
            cout << "Result: T(n) = Θ(n^log_" << b << "(" << a << "))\n";
        } else if (a == pow(fn_info.second, log_b(a))) {
            cout << "Extended Case: a == " << fn_info.second << "^log_b(a)\n";
            cout << "Result: T(n) = Θ(" << f_n << " log n)\n";
        } else {
            cout << "Extended Case: a < " << fn_info.second << "^log_b(a)\n";
            cout << "Result: T(n) = Θ(" << f_n << ")\n";
        }
    }
    else {
        cout << "Standard Master Theorem doesn't apply. Trying Extended Master Theorem...\n";
        
        // Extended Master Theorem approximation
        if (fn_info.first == "logpower") {
            double k = fn_info.second;
            if (k > -1) {
                cout << "Extended Master Theorem Case: f(n) = Θ(log^k n)\n";
                cout << "Result: T(n) = Θ(n^log_" << b << "(" << a << ") log^" << (k+1) << " n)\n";
            } else {
                cout << "Extended Master Theorem Case: f(n) = Θ(log^k n)\n";
                cout << "Result: T(n) = Θ(n^log_" << b << "(" << a << "))\n";
            }
        }
        else {
            cout << "Unable to determine solution with current methods.\n";
        }
    }
}

// Decreasing function solver with all cases
void solveDecreasingFunction(int a, int b, const string& f_n) {
    auto fn_info = parseFn(f_n);
    
    cout << "\nSolving decreasing function recurrence:\n";
    cout << "T(n) = " << a << "T(n - " << b << ") + " << f_n << "\n";
    
    if (a == 1) {
        if (fn_info.first == "constant") {
            cout << "Result: T(n) = Θ(n)\n";
        }
        else if (fn_info.first == "polynomial") {
            cout << "Result: T(n) = Θ(n^" << (fn_info.second + 1) << ")\n";
        }
        else if (fn_info.first == "logarithmic") {
            cout << "Result: T(n) = Θ(n log n)\n";
        }
        else if (fn_info.first == "exponential") {
            cout << "Result: T(n) = Θ(" << f_n << ")\n";
        }
        else {
            cout << "Result: T(n) = Θ(n * " << f_n << ")\n";
        }
    }
    else if (a > 1) {
        double root = pow(a, 1.0/b);
        if (fn_info.first == "constant") {
            cout << "Result: T(n) = Θ(" << root << "^n)\n";
        }
        else if (fn_info.first == "polynomial") {
            cout << "Result: T(n) = Θ(" << root << "^n * n^" << fn_info.second << ")\n";
        }
        else if (fn_info.first == "logarithmic") {
            cout << "Result: T(n) = Θ(" << root << "^n * log n)\n";
        }
        else if (fn_info.first == "exponential") {
            if (root > fn_info.second) {
                cout << "Result: T(n) = Θ(" << root << "^n)\n";
            }
            else if (abs(root - fn_info.second) < 1e-9) {
                cout << "Result: T(n) = Θ(n * " << f_n << ")\n";
            }
            else {
                cout << "Result: T(n) = Θ(" << f_n << ")\n";
            }
        }
        else {
            cout << "Result: T(n) = Θ(" << root << "^n * poly(n))\n";
        }
    }
    else {
        cout << "Invalid value for a (must be ≥ 1)\n";
    }
}

// Cluster method for different subproblem sizes
void solveClusterMethod(double b1, double b2, const string& f_n) {
    auto fn_info = parseFn(f_n);
    double alpha1 = 1.0 / b1;
    double alpha2 = 1.0 / b2;
    double alpha = alpha1 + alpha2;
    
    cout << "\nApplying Cluster Method:\n";
    cout << "T(n) = T(n/" << b1 << ") + T(n/" << b2 << ") + " << f_n << "\n";
    
    if (alpha < 1) {
        double p = -log(alpha) / log(max(alpha1, alpha2));
        
        if (fn_info.first == "constant") {
            cout << "Result: T(n) = Θ(n^" << p << ")\n";
        }
        else if (fn_info.first == "polynomial") {
            double k = fn_info.second;
            if (k > p) {
                cout << "Result: T(n) = Θ(" << f_n << ")\n";
            }
            else if (abs(k - p) < 1e-9) {
                cout << "Result: T(n) = Θ(" << f_n << " log n)\n";
            }
            else {
                cout << "Result: T(n) = Θ(n^" << p << ")\n";
            }
        }
        else if (fn_info.first == "logarithmic") {
            cout << "Result: T(n) = Θ(n^" << p << " log n)\n";
        }
        else {
            cout << "Result: T(n) = O(n^" << p << ")\n";
        }
    }
    else {
        cout << "Cluster Method: α = " << alpha << " ≥ 1\n";
        if (fn_info.first == "constant") {
            cout << "Result: T(n) = Θ(n)\n";
        }
        else if (fn_info.first == "polynomial") {
            cout << "Result: T(n) = Θ(" << f_n << ")\n";
        }
        else if (fn_info.first == "logarithmic") {
            cout << "Result: T(n) = Θ(n log n)\n";
        }
        else {
            cout << "Result: T(n) = Θ(n * " << f_n << ")\n";
        }
    }
}

// Akra-Bazzi method for more general cases
void solveAkraBazzi(const vector<int>& a, const vector<double>& b, const string& f_n) {
    cout << "\nApplying Akra-Bazzi Method:\n";
    cout << "T(n) = ";
    for (size_t i = 0; i < a.size(); ++i) {
        if (i > 0) cout << " + ";
        cout << a[i] << "T(n/" << b[i] << ")";
    }
    cout << " + " << f_n << "\n";
    
    // Solve sum(a_i * b_i^p) = 1 for p
    double p = 1.0;
    double epsilon = 1e-6;
    double diff = 1.0;
    int iterations = 0;
    
    while (abs(diff) > epsilon && iterations < 100) {
        double sum = 0.0;
        for (size_t i = 0; i < a.size(); ++i) {
            sum += a[i] * pow(b[i], p);
        }
        diff = sum - 1.0;
        p -= diff / 2.0; // Simple adjustment for demonstration
        iterations++;
    }
    
    auto fn_info = parseFn(f_n);
    
    cout << "Found p ≈ " << p << " as solution to sum(a_i * b_i^p) = 1\n";
    
    if (fn_info.first == "polynomial") {
        double k = fn_info.second;
        if (k > p) {
            cout << "Result: T(n) = Θ(" << f_n << ")\n";
        }
        else if (abs(k - p) < 1e-9) {
            cout << "Result: T(n) = Θ(n^" << p << " log n)\n";
        }
        else {
            cout << "Result: T(n) = Θ(n^" << p << ")\n";
        }
    }
    else if (fn_info.first == "logarithmic") {
        cout << "Result: T(n) = Θ(n^" << p << " log n)\n";
    }
    else if (fn_info.first == "constant") {
        cout << "Result: T(n) = Θ(n^" << p << ")\n";
    }
    else {
        cout << "Result: T(n) = Θ(n^" << p << " * poly(log n))\n";
    }
}

int main() {
    cout << "=== Advanced Recurrence Solver ===\n";
    cout << "1. Dividing function (subproblems of same size - Master Theorem)\n";
    cout << "2. Dividing function (subproblems of different sizes - Cluster Method)\n";
    cout << "3. Decreasing function\n";
    cout << "4. General case (Akra-Bazzi Method)\n";
    cout << "Enter your choice (1-4): ";
    
    int choice;
    cin >> choice;
    
    if (choice == 1) {
        int a, b;
        string f_n;
        
        cout << "Enter number of subproblems (a): ";
        cin >> a;
        cout << "Enter size divisor (b): ";
        cin >> b;
        cout << "Enter work function f(n) (e.g., n^2, log n, n, 1, 2^n): ";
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
        
        solveClusterMethod(b1, b2, f_n);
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
    else if (choice == 4) {
        int num_terms;
        cout << "Enter number of recursive terms: ";
        cin >> num_terms;
        
        vector<int> a_terms;
        vector<double> b_terms;
        
        for (int i = 0; i < num_terms; ++i) {
            int a;
            double b;
            cout << "Enter a_" << (i+1) << ": ";
            cin >> a;
            cout << "Enter b_" << (i+1) << ": ";
            cin >> b;
            a_terms.push_back(a);
            b_terms.push_back(b);
        }
        
        string f_n;
        cout << "Enter work function f(n) (e.g., n^2, log n, n, 1): ";
        cin.ignore();
        getline(cin, f_n);
        
        solveAkraBazzi(a_terms, b_terms, f_n);
    }
    else {
        cout << "Invalid choice!\n";
    }
    
    return 0;
}