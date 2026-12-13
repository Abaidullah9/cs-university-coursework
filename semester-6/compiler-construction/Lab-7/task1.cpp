#include <iostream>
#include <string>
#include <vector>

using namespace std;

void generateStrings(string current, char state, int maxLength, vector<string> &results)
{
    // If we reach state A, it translates to epsilon (empty string), marking a valid end.
    if (state == 'A')
    {
        results.push_back(current);
        return;
    }

    // Process State B rules while staying within the target length
    if (state == 'B' && current.length() < maxLength)
    {
        generateStrings(current + "a", 'B', maxLength, results); // B -> aB
        generateStrings(current + "b", 'B', maxLength, results); // B -> bB
        generateStrings(current + "b", 'A', maxLength, results); // B -> bA
    }
}

bool isValidString(const string &str)
{
    if (str.empty())
        return false; // Minimum length is 1 (B -> bA -> b)

    // Check if it only contains 'a' and 'b', and ends with 'b'
    for (char c : str)
    {
        if (c != 'a' && c != 'b')
            return false;
    }
    return str.back() == 'b';
}

int main()
{
    int targetLength = 4;
    vector<string> validStrings;

    generateStrings("", 'B', targetLength, validStrings);
    cout << " Generated Strings (Up to length " << targetLength << ") \n";
    for (const string &s : validStrings)
    {
        cout << s << endl;
    }
    cout << "\n\n";

    string input;
    cout << "Enter a string to validate: ";
    cin >> input;

    cout << "Tokens: ";
    for (char c : input)
    {
        cout << "['" << c << "'] ";
    }
    cout << "\n";

    if (isValidString(input))
    {
        cout << "Validation Result: Valid String\n";
    }
    else
    {
        cout << "Validation Result: Invalid String\n";
    }

    return 0;
}