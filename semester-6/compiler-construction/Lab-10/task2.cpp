#include <iostream>
#include <vector>
#include <string>
#include <map>
#include <sstream>

using namespace std;

class PhraseLevelParser
{
private:
    map<string, map<string, int>> table;

    bool is_non_terminal(const string &symbol) { return table.find(symbol) != table.end(); }

public:
    PhraseLevelParser()
    {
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
    }

    void parse(vector<string> input)
    {
        if (input.empty())
            return;
        if (input.back() != "$")
            input.push_back("$");

        vector<string> stack = {"$", "E"};
        int errors = 0;

        cout << "\n--- TASK 2: PHRASE-LEVEL RECOVERY ---\n";

        while (!stack.empty())
        {
            string top = stack.back();
            string curr = input.front();

            if (top == "$" && curr == "$")
            {
                cout << "Parse successful with " << errors << " error correction(s).\n";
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
                errors++;
                cout << "[ERROR] Unexpected token: '" << curr << "' | Stack expects: '" << top << "'\n";

                // TASK 2: PHRASE-LEVEL LOGIC
                if ((top == "E'" || top == "T'") && curr == "id")
                {
                    cout << "[PHRASE-LEVEL] Inserting missing '+' between operands.\n";
                    input.insert(input.begin(), "+");
                }
                else if ((top == "T" || top == "F") && (curr == "+" || curr == "*"))
                {
                    cout << "[PHRASE-LEVEL] Deleting extra operator '" << curr << "'.\n";
                    input.erase(input.begin());
                }
                else if ((top == "T" || top == "F") && (curr == ")" || curr == "$"))
                {
                    cout << "[PHRASE-LEVEL] Inserting missing 'id' operand.\n";
                    input.insert(input.begin(), "id");
                }
                else if (top == ")" && curr != ")")
                {
                    cout << "[PHRASE-LEVEL] Inserting missing ')'.\n";
                    input.insert(input.begin(), ")");
                }
                else
                {
                    cout << "[FALLBACK] Unable to fix locally, deleting token '" << curr << "'.\n";
                    input.erase(input.begin());
                }
                continue;
            }

            stack.pop_back();
            int rule_num = table[top][curr];
            if (rule_num == 1)
            {
                stack.push_back("E'");
                stack.push_back("T");
            }
            else if (rule_num == 2)
            {
                stack.push_back("E'");
                stack.push_back("T");
                stack.push_back("+");
            }
            else if (rule_num == 4)
            {
                stack.push_back("T'");
                stack.push_back("F");
            }
            else if (rule_num == 5)
            {
                stack.push_back("T'");
                stack.push_back("F");
                stack.push_back("*");
            }
            else if (rule_num == 7)
            {
                stack.push_back(")");
                stack.push_back("E");
                stack.push_back("(");
            }
            else if (rule_num == 8)
            {
                stack.push_back("id");
            }
        }
    }
};

int main()
{
    PhraseLevelParser parser;
    string input_line;

    cout << "Predictive Parser (Phrase-Level Recovery)\n";
    cout << "Try missing operators (id id), extra operators (+ +), or missing operands (+ *)\n";
    cout << "Type 'quit' or 'exit' to stop.\n";
    cout << "--------------------------------------------------\n";

    while (true)
    {
        cout << "\nEnter expression > ";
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