#include <iostream>
#include <string>
#include <vector>
#include <set>
#include <cctype>

using namespace std;

void solveProblem2(string code)
{

    set<string> identifiers;
    set<string> literals;
    vector<string> errors;

    int i = 0;
    int n = code.length();

    cout << "Tokens Found:\n";

    while (i < n)
    {
        // 1. Skip Whitespace
        if (isspace(code[i]))
        {
            i++;
            continue;
        }

        // 2. String Literals
        if (code[i] == '"')
        {
            string str = "\"";
            i++;
            bool closed = false;
            while (i < n && code[i] != '\n')
            {
                str += code[i];
                if (code[i] == '"')
                {
                    closed = true;
                    i++;
                    break;
                }
                i++;
            }
            if (closed)
            {
                cout << "  [STRING] " << str << "\n";
                literals.insert(str);
            }
            else
            {
                errors.push_back("Unclosed string: " + str);
            }
        }
        // 3. Identifiers & Keywords
        else if (isalpha(code[i]) || code[i] == '_')
        {
            string id = "";
            while (i < n && (isalnum(code[i]) || code[i] == '_'))
            {
                id += code[i++];
            }
            cout << "  [ID] " << id << "\n";
            identifiers.insert(id);
        }
        // 4. Numbers (Integers & Floats)
        else if (isdigit(code[i]))
        {
            string num = "";
            while (i < n && isdigit(code[i]))
            {
                num += code[i++];
            }
            if (i < n && code[i] == '.')
            { // Decimal part
                num += code[i++];
                while (i < n && isdigit(code[i]))
                {
                    num += code[i++];
                }
            }
            cout << "  [NUMBER] " << num << "\n";
            literals.insert(num);
        }
        // 5. Operators (Multi and Single Character)
        else if (string("=!<>-+*/").find(code[i]) != string::npos)
        {
            string op = "";
            op += code[i++];
            // Check for two-character operators like ==, !=, <=, >=
            if (i < n && code[i] == '=' && (op == "=" || op == "!" || op == "<" || op == ">"))
            {
                op += code[i++];
            }
            cout << "  [OP] " << op << "\n";
        }
        // 6. Nested Structures
        else if (string("(){}[]").find(code[i]) != string::npos)
        {
            cout << "  [NEST] " << code[i++] << "\n";
        }
        // 7. Punctuation
        else if (string(".,;").find(code[i]) != string::npos)
        {
            cout << "  [PUNCT] " << code[i++] << "\n";
        }
        // 8. Invalid Tokens
        else
        {
            errors.push_back(string("Invalid token: ") + code[i]);
            i++;
        }
    }

    cout << "\nSymbol Table:\n  Identifiers: ";
    for (const auto &id : identifiers)
        cout << id << " ";
    cout << "\n  Literals: ";
    for (const auto &lit : literals)
        cout << lit << " ";

    cout << "\n\nErrors Reported:\n";
    for (const auto &err : errors)
        cout << "  Lexical Error: " << err << "\n";
    cout << "\n";
}

int main()
{
    string code = R"(
        int main() {
            x = 10;
            if (x >= 5.5) {
                print("Hello");
                print("Unclosed string example);
            }
            @ # 
        }
    )";
    solveProblem2(code);
    return 0;
}