#include <iostream>
#include <fstream>
#include <thread>
#include <mutex>
#include <condition_variable>
#include <vector>
#include <regex>
#include <stack>
#include <sstream>

using namespace std;


const int SIZE = 256;
char bufferA[SIZE], bufferB[SIZE];
bool A_ready = false, B_ready = false, done = false;

mutex mtx;
condition_variable cv;


struct Token {
    string type;
    string value;
};

vector<Token> tokens;


struct Symbol {
    string name;
    string type;
    int address;
    string scope;
    string value;
};

class SymbolTable {
    vector<Symbol> table;
    int currentAddress = 1000;

public:
    void insert(string name, string type, string scope) {
        for (auto &s : table) {
            if (s.name == name && s.scope == scope){
                cout<<"Error Duplicate";
            }
                return; 
        }
        table.push_back({name, type, currentAddress++, scope, ""});
    }

    void update(string name, string val) {
        for (auto &s : table) {
            if (s.name == name) {
                s.value = val;
                return;
            }
        }
    }

    string get(string name) {
        for (auto &s : table) {
            if (s.name == name)
                return s.value;
        }
        return "0";
    }

    bool exists(string name, string scope) {
        for (auto &s : table)
            if (s.name == name && s.scope == scope)
                return true;
        return false;
    }

    void display() {
        cout << "\n--- SYMBOL TABLE ---\n";
        cout << "Name\tType\tAddress\tScope\tValue\n";
        cout << "\n";

        for (auto &s : table) {
            cout << s.name << "\t"
                 << s.type << "\t"
                 << s.address << "\t"
                 << s.scope << "\t"
                 << s.value << "\n";
        }
    }
};

SymbolTable symtab;



regex KEYWORD("^(int|float|char|double)$");
regex IDENTIFIER("^[a-zA-Z_][a-zA-Z0-9_]*$");
regex NUMBER("^[0-9]+(\\.[0-9]+)?$");
regex OPERATOR("^(\\+|\\-|\\*|/|=)$");
regex SYMBOL("^[{}();,]$");


void lexical(string code) {

    int i = 0;

    while (i < code.size()) {

        if (isspace(code[i])) {
            i++;
            continue;
        }

        // STRING
        if (code[i] == '"') {
            string str = "\"";
            i++;

            while (i < code.size() && code[i] != '"')
                str += code[i++];

            if (i < code.size()) {
                str += "\"";
                i++;
                tokens.push_back({"STRING", str});
            } else {
                tokens.push_back({"ERROR", "Unclosed string"});
            }
        }

        // IDENTIFIER / KEYWORD
        else if (isalpha(code[i]) || code[i] == '_') {
            string word;

            while (i < code.size() && (isalnum(code[i]) || code[i]=='_'))
                word += code[i++];

            if (regex_match(word, KEYWORD))
                tokens.push_back({"KEYWORD", word});
            else
                tokens.push_back({"IDENTIFIER", word});
        }

        // NUMBER
        else if (isdigit(code[i])) {
            string num;

            while (i < code.size() && (isdigit(code[i]) || code[i]=='.'))
                num += code[i++];

            tokens.push_back({"NUMBER", num});
        }

        // OPERATOR
        else if (string("+-*/=").find(code[i]) != string::npos) {
            tokens.push_back({"OPERATOR", string(1, code[i])});
            i++;
        }

        // SYMBOL
        else if (string("{}();,").find(code[i]) != string::npos) {
            tokens.push_back({"SYMBOL", string(1, code[i])});
            i++;
        }

        else {
            tokens.push_back({"UNKNOWN", string(1, code[i])});
            i++;
        }
    }
}


int precedence(string op) {
    if (op == "+" || op == "-") return 1;
    if (op == "*" || op == "/") return 2;
    return 0;
}

double apply(double a, double b, string op) {
    if (op == "+") return a + b;
    if (op == "-") return a - b;
    if (op == "*") return a * b;
    if (op == "/") return b != 0 ? a / b : 0;
    return 0;
}

double evaluate(int &i) {
    stack<double> values;
    stack<string> ops;

    while (i < tokens.size()) {
        Token t = tokens[i];

        if (t.type == "NUMBER")
            values.push(stod(t.value));

        else if (t.type == "IDENTIFIER")
            values.push(stod(symtab.get(t.value)));

        else if (t.type == "OPERATOR" && t.value != "=") {

            while (!ops.empty() &&
                   precedence(ops.top()) >= precedence(t.value)) {
                double b = values.top(); values.pop();
                double a = values.top(); values.pop();
                string op = ops.top(); ops.pop();
                values.push(apply(a, b, op));
            }
            ops.push(t.value);
        }
        else break;

        i++;
    }

    while (!ops.empty()) {
        double b = values.top(); values.pop();
        double a = values.top(); values.pop();
        string op = ops.top(); ops.pop();
        values.push(apply(a, b, op));
    }

    return values.top();
}


void parse() {
    string scope = "global";

    for (int i = 0; i < tokens.size(); i++) {

        if (tokens[i].value == "{") scope = "local";
        else if (tokens[i].value == "}") scope = "global";

        // declaration
        else if (tokens[i].type == "KEYWORD") {

            string type = tokens[i].value;
            string var = tokens[i+1].value;

            symtab.insert(var, type, scope);

            if (tokens[i+2].value == "=") {
                i += 3;

                if (tokens[i].type == "STRING") {
                    symtab.update(var, tokens[i].value);
                } else {
                    double val = evaluate(i);
                    symtab.update(var, to_string(val));
                }
            }
        }

        // assignment
        else if (tokens[i].type == "IDENTIFIER" &&
                 tokens[i+1].value == "=") {

            string var = tokens[i].value;

            if (!symtab.exists(var, scope))
                symtab.insert(var, "int", scope);

            i += 2;
            double val = evaluate(i);
            symtab.update(var, to_string(val));
        }
    }
}


void producer() {
    ifstream fin("input.txt");
    bool useA = true;

    while (!fin.eof()) {
        unique_lock<mutex> lock(mtx);

        cv.wait(lock, [&] {
            return (useA && !A_ready) ||
                   (!useA && !B_ready);
        });

        if (useA) {
            fin.getline(bufferA, SIZE);
            A_ready = true;
        } else {
            fin.getline(bufferB, SIZE);
            B_ready = true;
        }

        useA = !useA;
        cv.notify_all();
    }

    done = true;
    cv.notify_all();
}


void consumer() {
    while (true) {
        unique_lock<mutex> lock(mtx);

        cv.wait(lock, [] {
            return A_ready || B_ready || done;
        });

        if (done && !A_ready && !B_ready)
            break;

        if (A_ready) {
            lexical(bufferA);
            A_ready = false;
        }
        else if (B_ready) {
            lexical(bufferB);
            B_ready = false;
        }

        cv.notify_all();
    }
}


int main() {

    thread t1(producer);
    thread t2(consumer);

    t1.join();
    t2.join();

    cout << "\n--- TOKENS ---\n";
    for (auto &t : tokens)
        cout << t.type << " : " << t.value << endl;

    parse();

    symtab.display();

    return 0;
}