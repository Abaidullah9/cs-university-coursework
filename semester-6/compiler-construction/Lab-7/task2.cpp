#include <iostream>
#include <string>

using namespace std;

// Pre-processing: Validate that the input contains only {a, b, c}
bool isValidAlphabet(const string &str)
{
    for (char c : str)
    {
        if (c != 'a' && c != 'b' && c != 'c')
            return false;
    }
    return true;
}

// Implementation 1: Using goto statements
bool dfaUsingGoto(const string &str)
{
    int i = 0;
    int len = str.length();

q0:
    if (i == len)
        return false;
    if (str[i] == 'a')
    {
        i++;
        goto q1;
    }
    if (str[i] == 'b')
    {
        i++;
        goto q2;
    }
    if (str[i] == 'c')
    {
        i++;
        goto q3;
    }

q1:
    if (i == len)
        return true; // Reached end of string at accepting state
    if (str[i] == 'a' || str[i] == 'b')
    {
        i++;
        goto q0;
    }
    if (str[i] == 'c')
    {
        i++;
        goto q3;
    }

q2:
    if (i == len)
        return false;
    if (str[i] == 'a' || str[i] == 'b')
    {
        i++;
        goto q0;
    }
    if (str[i] == 'c')
    {
        i++;
        goto q3;
    }

q3:
    return false; // Dead state, string is permanently rejected
}

bool dfaUsingSwitch(const string &str)
{
    int state = 0; // 0: q0, 1: q1 (accept), 2: q2, 3: q3 (dead)

    for (char c : str)
    {
        switch (state)
        {
        case 0:
            if (c == 'a')
                state = 1;
            else if (c == 'b')
                state = 2;
            else if (c == 'c')
                state = 3;
            break;
        case 1:
        case 2:
            // From either odd-length state, 'a' or 'b' takes us back to even length
            if (c == 'a' || c == 'b')
                state = 0;
            else if (c == 'c')
                state = 3;
            break;
        case 3:
            // Trap state; do nothing
            break;
        }
    }
    return (state == 1); // Only valid if terminating on q1
}

int main()
{
    string input;
    cout << "Enter a string to process in the DFA (Alphabet {a, b, c}): ";
    cin >> input;

    if (!isValidAlphabet(input))
    {
        cout << "Error: String contains characters outside the alphabet {a, b, c}.\n";
        return 1;
    }

    // Process with Goto
    cout << "\n--- Processing using 'goto' DFA ---\n";
    if (dfaUsingGoto(input))
    {
        cout << "Result: String is ACCEPTED.\n";
    }
    else
    {
        cout << "Result: String is REJECTED.\n";
    }

    // Process with Switch
    cout << "\n--- Processing using 'switch' DFA ---\n";
    if (dfaUsingSwitch(input))
    {
        cout << "Result: String is ACCEPTED.\n";
    }
    else
    {
        cout << "Result: String is REJECTED.\n";
    }

    return 0;
}