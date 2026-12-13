#include <iostream>
#include <cmath>
#include <string>
#include <cctype> // For isdigit()
using namespace std;

// Modular arithmetic functions
int modular_addition(int a, int b, int n) {
    return ((a % n) + (b % n) + n) % n;
}

int modular_subtraction(int a, int b, int n) {
    return ((a % n) - (b % n) + n) % n;
}

int modular_multiplication(int a, int b, int n) {
    return ((a % n) * (b % n)) % n;
}

int modular_exponential(int a, int b, int n) {
    int result = 1;
    a = a % n;
    while (b > 0) {
        if (b % 2 == 1) {
            result = modular_multiplication(result, a, n);
        }
        a = modular_multiplication(a, a, n);
        b /= 2;
    }
    return result;
}

// Function to evaluate the polynomial modulo n
int evaluate_polynomial_mod(string operation, int x, int n) {
    // Remove spaces from the string
    operation.erase(remove(operation.begin(), operation.end(), ' '), operation.end());

    int result = 0;
    int coefficient = 0;
    int power = 0;
    char op = '+'; // Default operator is addition

    for (size_t i = 0; i < operation.length(); i++) {
        if (isdigit(operation[i])) {
            // Parse the coefficient or constant
            int num = 0;
            while (i < operation.length() && isdigit(operation[i])) {
                num = num * 10 + (operation[i] - '0');
                i++;
            }
            i--;

            if (i + 1 < operation.length() && operation[i + 1] == 'x') {
                coefficient = num;
            } else {
                if (op == '+') {
                    result = modular_addition(result, num, n);
                } else if (op == '-') {
                    result = modular_subtraction(result, num, n);
                }
            }
        } else if (operation[i] == 'x') {
            // Handle terms involving 'x'
            if (i + 1 < operation.length() && operation[i + 1] == '^') {
                i += 2; // Skip 'x^'
                power = 0;
                while (i < operation.length() && isdigit(operation[i])) {
                    power = power * 10 + (operation[i] - '0');
                    i++;
                }
                i--;

                int term = modular_exponential(x, power, n);
                term = modular_multiplication(coefficient, term, n);
                if (op == '+') {
                    result = modular_addition(result, term, n);
                } else if (op == '-') {
                    result = modular_subtraction(result, term, n);
                }
            } else {
                int term = modular_multiplication(coefficient, x, n);
                if (op == '+') {
                    result = modular_addition(result, term, n);
                } else if (op == '-') {
                    result = modular_subtraction(result, term, n);
                }
            }
            coefficient = 0; // Reset coefficient for the next term
        } else if (operation[i] == '+' || operation[i] == '-') {
            op = operation[i];
        }
    }

    return result;
}

int main() {
    string operation = "2x^3 + 5x^2 + 7x + 5";
    int n = 4, x = 3;

    int result = evaluate_polynomial_mod(operation, x, n);
    cout << "Result: " << result << endl;

    return 0;
}
