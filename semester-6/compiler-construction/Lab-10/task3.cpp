#include <iostream>
#include <vector>
#include <string>
#include <map>
#include <sstream>
#include <algorithm>

using namespace std;

struct ErrorLog
{
    string type, suggestion;
};

class ComprehensiveParser
{
private:
    map<string, map<string, int>> table;
    map<string, vector<string>> sync;
    vector<ErrorLog> errors;

public:
    ComprehensiveParser()
    {
        table["P"]["begin"] = 1;
        table["SL"]["id"] = 2;
        table["SL"]["if"] = 2;
        table["SL'"][";"] = 3;
        table["SL'"]["end"] = 4;
        table["S"]["id"] = 5;
        table["S"]["if"] = 6;
        table["E"]["id"] = 7;

        sync["SL"] = {"end"};
        sync["S"] = {";", "end"};
        sync["E"] = {"then", ";", "end"};
    }

    void parse(vector<string> input)
    {
        if (input.empty())
            return;
        if (input.back() != "$")
            input.push_back("$");

        vector<string> stack = {"$", "P"};
        errors.clear();

        cout << "\n--- TASK 3: COMPREHENSIVE PIPELINE ---\n";

        while (!stack.empty())
        {
            string top = stack.back();
            string curr = input.front();

            if (top == "$" && curr == "$")
                break;

            if (top == curr)
            {
                stack.pop_back();
                input.erase(input.begin());
                continue;
            }

            bool is_error = (table.find(top) != table.end() && table[top].find(curr) == table[top].end()) ||
                            (table.find(top) == table.end() && top != curr);

            if (is_error)
            {
                bool recovered = false;

                // 1. PHRASE-LEVEL
                if (top == "SL'" && curr == "id")
                {
                    errors.push_back({"Missing Semicolon", "Inserted ';' before '" + curr + "'"});
                    input.insert(input.begin(), ";");
                    recovered = true;
                }
                else if (top == "then" && curr != "then")
                {
                    errors.push_back({"Missing Keyword", "Inserted 'then'"});
                    input.insert(input.begin(), "then");
                    recovered = true;
                }

                // 2. PANIC MODE FALLBACK
                if (!recovered)
                {
                    if (sync.find(top) != sync.end())
                    {
                        auto s = sync[top];
                        if (find(s.begin(), s.end(), curr) != s.end())
                        {
                            errors.push_back({"Panic Mode", "Popped stack symbol '" + top + "' to sync on '" + curr + "'"});
                            stack.pop_back();
                        }
                        else
                        {
                            errors.push_back({"Panic Mode", "Skipped token '" + curr + "'"});
                            input.erase(input.begin());
                        }
                    }
                    else
                    {
                        stack.pop_back(); // Pop unhandled terminals
                    }
                }
                continue;
            }

            stack.pop_back();
            int rule = table[top][curr];
            if (rule == 1)
            {
                stack.push_back("end");
                stack.push_back("SL");
                stack.push_back("begin");
            }
            else if (rule == 2)
            {
                stack.push_back("SL'");
                stack.push_back("S");
            }
            else if (rule == 3)
            {
                stack.push_back("SL");
                stack.push_back(";");
            }
            else if (rule == 5)
            {
                stack.push_back("E");
                stack.push_back(":=");
                stack.push_back("id");
            }
            else if (rule == 6)
            {
                stack.push_back("S");
                stack.push_back("then");
                stack.push_back("E");
                stack.push_back("if");
            }
            else if (rule == 7)
            {
                stack.push_back("id");
            }
        }

        // 3. ERROR REPORTING
        cout << "\nPARSE COMPLETE.\n";
        cout << "Errors Detected & Handled: " << errors.size() << "\n";
        for (size_t i = 0; i < errors.size(); ++i)
        {
            cout << " - [" << errors[i].type << "]: " << errors[i].suggestion << "\n";
        }
    }
};

int main()
{
    ComprehensiveParser parser;
    string input_line;

    cout << "Predictive Parser (Comprehensive Error Pipeline)\n";
    cout << "Test grammar: P -> begin S_list end | S_list -> S ; S_list | S -> id := E | if E then S\n";
    cout << "Try missing semicolons (begin id := id id := id end)\n";
    cout << "Type 'quit' or 'exit' to stop.\n";
    cout << "--------------------------------------------------\n";

    while (true)
    {
        cout << "\nEnter code block > ";
        if (!getline(cin, input_line))
            break;
        if (input_line == "quit" || input_line == "exit")
            break;
        if (input_line.empty())
            continue;

        vector<string> tokens;
        stringstream ss(input_line);
        string token;
        while (ss >> token)
            tokens.push_back(token);

        if (!tokens.empty())
            parser.parse(tokens);
    }
    return 0;
}