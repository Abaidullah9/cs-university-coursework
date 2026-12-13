#include <iostream>
#include <string>

using namespace std;

int main() {
    // 1. A 10-line source program stored as a "Raw String"
    string sourceCode = R"(
    int a = 10; // First variable
    int b = 20; // Second variable
    /* Now we calculate 
       the total sum */
    int sum = a + b;
    float average; 
    // Perform division
    average = sum / 2.0;
    return 0; /* end of 
    main function */
    )";

    int n = sourceCode.length();
    cout << "--- Scanning for Comments ---" << endl;

    for (int i = 0; i < n; i++) {
        // Look for Single-line: //
        if (i + 1 < n && sourceCode[i] == '/' && sourceCode[i + 1] == '/') {
            cout << "Line Comment -> ";
            while (i < n && sourceCode[i] != '\n') {
                cout << sourceCode[i];
                i++;
            }
            cout << endl;
        }
        // Look for Multi-line: /* ... */
        else if (i + 1 < n && sourceCode[i] == '/' && sourceCode[i + 1] == '*') {
            cout << "Block Comment -> ";
            cout << "/*";
            i += 2;
            while (i + 1 < n && !(sourceCode[i] == '*' && sourceCode[i + 1] == '/')) {
                cout << sourceCode[i];
                i++;
            }
            cout << "*/" << endl;
            i++; 
        }
    }

    return 0;
}