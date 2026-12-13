#include <iostream>
#include <regex>
using namespace std;

int main() {
    string email, mobile;

    cout << "Enter Email: ";
    cin >> email;

    cout << "Enter Mobile Number: ";
    cin >> mobile;

    // Email regex
    regex emailPattern(R"(^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$)");

    // Mobile regex (Pakistan format: 10–11 digits)
    regex mobilePattern(R"(^[0-9]{10,11}$)");

    // Check email
    if (regex_match(email, emailPattern))
        cout << "Valid Email\n";
    else
        cout << "Invalid Email\n";

    // Check mobile
    if (regex_match(mobile, mobilePattern))
        cout << "Valid Mobile Number\n";
    else
        cout << "Invalid Mobile Number\n";

    return 0;
}