#include <iostream>
#include <vector>
#include <string>
#include <map>
#include <iomanip>
#include <algorithm>
#include <sstream> 

using namespace std;

class PanicModeParser
{
private:
    map<int, pair<string, vector<string>>> grammar;
    map<string, map<string, int>> table;
    map<string, vector<string>> sync_tokens;

    bool is_non_terminal(const string &symbol) { return table.find(symbol) != table.end(); }
    string join(const vector<string> &vec)
    {
        string res = "";
        for (const auto &s : vec)
            res += s;
        return res;
    }

public:
    PanicModeParser()
    {
        grammar[1] = {"E", {"T", "E'"}};
        grammar[2] = {"E'", {"+", "T", "E'"}};
        grammar[3] = {"E'", {"ε"}};
        grammar[4] = {"T", {"F", "T'"}};
        grammar[5] = {"T'", {"*", "F", "T'"}};
        grammar[6] = {"T'", {"ε"}};
        grammar[7] = {"F", {"(", "E", ")"}};
        grammar[8] = {"F", {"id"}};

        table["E"]["id"] = 1;
        table["E"]["("] = 1;
        table["E'"]["+"] = 2;
        table["E'"][")"] = 3;
        table["E'"]["$"] = 3;
        table["T"]["id"] = 4;
        table["T"]["("] = 4;
        table["T'"]["+"] = 6;
        table["T'"]["*"] = 5;
        table["T'"][")"] = 6;
        table["T'"]["$"] = 6;
        table["F"]["id"] = 8;
        table["F"]["("] = 7;

        // TASK 1: Define Synchronizing Tokens
        sync_tokens["E"] = {"$", ")", ";"};
        sync_tokens["E'"] = {"$", ")", ";"};
        sync_tokens["T"] = {"+", "$", ")", ";"};
        sync_tokens["T'"] = {"+", "$", ")", ";"};
        sync_tokens["F"] = {"*", "+", "$", ")", ";"};
    }

    void parse(vector<string> input)
    {
        if (input.empty()) return;
        
        if (input.back() != "$")
            input.push_back("$");
            
        vector<string> stack = {"$", "E"};

        cout << "\n--- TASK 1: PANIC MODE PARSING ---\n";

        while (!stack.empty())
        {
            string top = stack.back();
            string curr = input.front();

            if (top == "$" && curr == "$")
            {
                cout << "Result: ACCEPT (End of Input)\n";
                return;
            }
            if (top == curr)
            {
                stack.pop_back();
                input.erase(input.begin());
                continue;
            }

            bool is_error = false;
            if (is_non_terminal(top))
            {
                if (table[top].find(curr) == table[top].end())
                    is_error = true;
            }
            else
                is_error = true;

            if (is_error)
            {
                // TASK 1: PANIC MODE LOGIC ONLY
                cout << "[ERROR] No table entry for Stack:'" << top << "' and Input:'" << curr << "'\n";
                cout << "[RECOVERY] Entering panic mode...\n";

                if (is_non_terminal(top))
                {
                    auto &sync_set = sync_tokens[top];
                    if (find(sync_set.begin(), sync_set.end(), curr) != sync_set.end())
                    {
                        cout << "[RECOVERY] Found sync token: " << curr << ". Popping stack.\n";
                        stack.pop_back();
                    }
                    else
                    {
                        cout << "[RECOVERY] Skipping input token: " << curr << "\n";
                        input.erase(input.begin());
                    }
                }
                else
                {
                    cout << "[RECOVERY] Popping terminal from stack: " << top << "\n";
                    stack.pop_back();
                }
                continue;
            }

            int rule_num = table[top][curr];
            auto rule = grammar[rule_num];
            stack.pop_back();
            if (rule.second[0] != "ε")
            {
                for (auto it = rule.second.rbegin(); it != rule.second.rend(); ++it)
                    stack.push_back(*it);
            }
        }
    }
};

int main()
{
    PanicModeParser parser;
    string input_line;

    cout << "Predictive Parser (Panic Mode Recovery)\n";
    cout << "Enter tokens separated by spaces (e.g., 'id + * id').\n";
    cout << "Type 'quit' or 'exit' to stop.\n";
    cout << "--------------------------------------------------\n";

    while (true)
    {
        cout << "\nEnter expression > ";
        
        // Read the entire line of input
        if (!getline(cin, input_line)) break;
        
        // Check for exit commands
        if (input_line == "quit" || input_line == "exit") break;
        if (input_line.empty()) continue;

        // Tokenize the input string by spaces
        vector<string> tokens;
        stringstream ss(input_line);
        string token;
        
        while (ss >> token)
        {
            tokens.push_back(token);
        }

        // Run the parser with the user's tokens
        if (!tokens.empty())
        {
            parser.parse(tokens);
        }
    }

    cout << "Program terminated.\n";
    return 0;
}