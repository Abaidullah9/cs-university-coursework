#include <iostream>
using namespace std;

int extended_euclidean_gcd(int a, int b, int &x, int &y) {
    if (b == 0) {
        x = 1;
        y = 0;
        return a;
    }
    int x1, y1, gcd = extended_euclidean_gcd(b, a % b, x1, y1);
    x = y1;
    y = x1 - (a / b) * y1;
    return gcd;
}

int modular_inverse(int a, int m) {
    int x, y, gcd = extended_euclidean_gcd(a, m, x, y);
    if (gcd != 1) {
        return -1;
    }
    return (x % m + m) % m;
}

int main() {
    int a, b;
    cout << "Enter two numbers a and b: ";
    cin >> a >> b;

    int x, y, gcd = extended_euclidean_gcd(a, b, x, y);
    cout << "GCD of " << a << " and " << b << " is: " << gcd << endl;
    cout << "Coefficients: x = " << x << ", y = " << y << endl;

    int inverse = modular_inverse(a, b);
    if (inverse == -1) {
        cout << "Modular inverse does not exist." << endl;
    } else {
        cout << "Modular inverse: " << inverse << endl;
    }

    return 0;
}
