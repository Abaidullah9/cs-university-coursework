#include <iostream>
#include <string>
#include <vector>
#include <cctype>

using namespace std;

bool isValidNumericGrammar(const string &token)
{
    if (token.empty() || !isdigit(token[0]))
     // Must start with a digit
    return false;

    bool has_dot = false;
    for (size_t i = 0; i < token.length(); i++)
    {
        if (token[i] == '.')
        {
            if (has_dot)
            // Error: Multiple decimal points found
                return false; 
            has_dot = true;
            // Error: Decimal must be followed by a digit
            if (i + 1 == token.length() || !isdigit(token[i + 1]))
                return false;
        }
        else if (!isdigit(token[i]))
        {
            return false; // Error: Contains invalid characters (e.g., letters)
        }
    }
    return true;
}

void solveProblem3(string text)
{
    string token = "";
    for (size_t i = 0; i <= text.length(); i++)
    {
        if (i < text.length() && !isspace(text[i]))
        {
            token += text[i];
        }
        else if (!token.empty())
        {

            // Check if the word contains at least one number to qualify it for testing
            bool has_number = false;
            for (char c : token)
                if (isdigit(c))
                    has_number = true;

            if (has_number)
            {
                if (isValidNumericGrammar(token))
                {
                    cout << "  VALID NUMERIC : " << token << "\n";
                }
                else
                {
                    cout << "  ERROR TOKEN  : " << token << " (Invalid sequence)\n";
                }
            }
            token = ""; // Reset for next word
        }
    }
}

int main()
{
    string text = "Valid numbers are 12 and 0.45 but not 12.45.6 or 45abc or .99";

    solveProblem3(text);
    return 0;
}