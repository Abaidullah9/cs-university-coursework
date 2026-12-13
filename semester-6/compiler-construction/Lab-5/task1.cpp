#include <iostream>
#include <vector>
#include <sstream>
#include <cctype>
using namespace std;

struct Symbol
{
    string name;
    string type;
    int address;
    string scope;
};

class SymbolTable
{
    vector<Symbol> table;
    int currentAddress = 1000;

public:
    void insert(string name, string type, string scope)
    {
        for (auto &sym : table)
        {
            if (sym.name == name && sym.scope == scope)
            {
                return;
            }
        }

        table.push_back({name, type, currentAddress++, scope});
    }

    void display()
    {
        cout << "\n--- SYMBOL TABLE ---\n";
        cout << "Name\tType\tAddress\tScope\n";
        cout << "-----------------------------------\n";

        for (auto &sym : table)
        {
            cout << sym.name << "\t"
                 << sym.type << "\t"
                 << sym.address << "\t"
                 << sym.scope << "\n";
        }
    }
};

bool isKeyword(string word)
{
    string keywords[] = {"int", "float", "char", "double"};
    for (string k : keywords)
        if (word == k)
            return true;
    return false;
}

bool isIdentifier(string word)
{
    if (!isalpha(word[0]))
        return false;
    for (char c : word)
        if (!isalnum(c) && c != '_')
            return false;
    return true;
}

string preprocess(string code)
{
    string result = "";
    for (char c : code)
    {
        if (c == ';' || c == '=' || c == '{' || c == '}')
            result += " " + string(1, c) + " ";
        else
            result += c;
    }
    return result;
}

void lexicalAnalyzer(string code)
{
    SymbolTable symTable;
    code = preprocess(code);

    stringstream ss(code);
    string word;

    string currentType = "";
    string scope = "global";
    bool isDeclaration = false;

    while (ss >> word)
    {

        if (word == "{")
        {
            cout << "{ -> SYMBOL\n";
            scope = "local";
        }
        else if (word == "}")
        {
            cout << "} -> SYMBOL\n";
            scope = "global";
        }
        else if (isKeyword(word))
        {
            cout << word << " -> KEYWORD\n";
            currentType = word;
            isDeclaration = true;
        }
        else if (isIdentifier(word))
        {
            cout << word << " -> IDENTIFIER\n";

            if (isDeclaration)
            {
                symTable.insert(word, currentType, scope);
            }
        }
        else if (word == ";")
        {
            cout << "; -> SYMBOL\n";
            isDeclaration = false;
            currentType = "";
        }
        else if (isdigit(word[0]))
        {
            cout << word << " -> NUMBER\n";
        }
        else
        {
            cout << word << " -> SYMBOL\n";
        }
    }

    symTable.display();
}

int main()
{
    string code = R"( 
        int a;
        float b;
        {
            int c;
            a = 10;
            b = 20.5;
        }
    )";

    lexicalAnalyzer(code);
    return 0;
}