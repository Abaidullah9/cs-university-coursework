#include <iostream>
#include <string>
#include <sstream>
#include <set>

using namespace std;

int main()
{
    // A complete dictionary of C++ keywords (Standard C++20/23)
    set<string> keywords = {
        "alignas", "alignof", "and", "and_eq", "asm", "atomic_cancel",
        "atomic_commit", "atomic_noexcept", "auto", "bitand", "bitor",
        "bool", "break", "case", "catch", "char", "char8_t", "char16_t",
        "char32_t", "class", "compl", "concept", "const", "consteval",
        "constexpr", "constinit", "const_cast", "continue", "co_await",
        "co_return", "co_yield", "decltype", "default", "delete", "do",
        "double", "dynamic_cast", "else", "enum", "explicit", "export",
        "extern", "false", "float", "for", "friend", "goto", "if",
        "inline", "int", "long", "main", "mutable", "namespace", "new",
        "noexcept", "not", "not_eq", "nullptr", "operator", "or", "or_eq",
        "private", "protected", "public", "reflexpr", "register",
        "reinterpret_cast", "requires", "return", "short", "signed",
        "sizeof", "static", "static_assert", "static_cast", "struct",
        "switch", "synchronized", "template", "this", "thread_local",
        "throw", "true", "try", "typedef", "typeid", "typename", "union",
        "unsigned", "using", "virtual", "void", "volatile", "wchar_t",
        "while", "xor", "xor_eq"};

    // Example 10-line source code string
    string sourceCode = R"(
    int main() {
        double first_number , float second_number , sum;
        sum = first_number + second_number;
           
    }
    )";

    stringstream ss(sourceCode);
    string word;

    cout << "Output :" << endl;

    while (ss >> word)
    {
        while (!word.empty() && (word.back() == ',' || word.back() == ';' ||
                                 word.back() == '(' || word.back() == ')' ||
                                 word.back() == '{' || word.back() == '}'))
        {
            word.pop_back();
        }

        // Skip if the word is empty after cleaning or is a basic math operator
        if (word.empty() || word == "=" || word == "+")
        {
            continue;
        }

        if (keywords.count(word))
        {
            cout << "<keyword, " << word << ">" << endl;
        }
        // 3. Check if the word is a Number
        // else if (isdigit(word[0]))
        // {
        //     // If the first character is a digit, we treat it as a number
        //     cout << "<number, " << word << ">" << endl;
        // }
        else
        {
            cout << "<Identifier, " << word << ">" << endl;
        }
    }

    return 0;
}