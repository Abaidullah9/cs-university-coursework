#include <iostream>
#include <cctype>
using namespace std;

bool isValidIdentifier(string str) {
    // Rule 1: First character must be letter or underscore
    if (!(isalpha(str[0]) || str[0] == '_'))
        return false;

    // Rule 2: Remaining characters
    for (char c : str) {
        if (!(isalnum(c) || c == '_'))
            return false;
    }

    return true;
}

int main() {
    string input;
    cout << "Enter identifier: ";
    cin >> input;

    if (isValidIdentifier(input))
        cout << "Valid Identifier\n";
    else
        cout << "Invalid Identifier\n";

    return 0;
}