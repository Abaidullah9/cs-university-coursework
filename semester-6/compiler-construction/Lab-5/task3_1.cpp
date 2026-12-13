#include <iostream>
#include <cctype>
using namespace std;

bool isValidEmail(const string& email) {
    size_t atPos = email.find('@');
    if (atPos == string::npos || atPos == 0 || atPos == email.length() - 1) return false;

    size_t dotPos = email.find('.', atPos);
    if (dotPos == string::npos || dotPos == atPos + 1 || dotPos == email.length() - 1) return false;

    for (char c : email) {
        if (isspace(c)) return false;
    }

    return true;
}

bool isValidMobile(const string& mobile) {
    if (mobile.length() < 10 || mobile.length() > 11) return false;
    for (char c : mobile) {
        if (!isdigit(c)) return false;
    }
    return true;
}

int main() {
    string email, mobile;

    cout << "Enter Email: ";
    cin >> email;

    cout << "Enter Mobile Number: ";
    cin >> mobile;

    // Check email
    if (isValidEmail(email))
        cout << "Valid Email\n";
    else
        cout << "Invalid Email\n";

    // Check mobile
    if (isValidMobile(mobile))
        cout << "Valid Mobile Number\n";
    else
        cout << "Invalid Mobile Number\n";

    return 0;
}
