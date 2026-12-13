#include <iostream>
#include <stack>
#include <sstream>
#include <vector>
#include <algorithm>
using namespace std;

bool isOperator(string s)
{
    return s == "+" || s == "-" || s == "*" || s == "/";
}

int precedence(string op)
{
    if (op == "+" || op == "-")
        return 1;
    if (op == "*" || op == "/")
        return 2;
    return 0;
}

double apply(double a, double b, string op)
{
    double result;
    if (op == "+")
        result = a + b;
    else if (op == "-")
        result = a - b;
    else if (op == "*")
        result = a * b;
    else
        result = a / b;

    cout << "Applied operator: " << op << endl;
    cout << "Left: " << a << " Right: " << b
         << " Result: " << result << endl;

    return result;
}

vector<string> split(string expr)
{
    vector<string> tokens;
    string temp = "";
    for (char c : expr)
    {
        if (c == ' ')
        {
            if (temp != "")
            {
                tokens.push_back(temp);
                temp = "";
            }
        }
        else if (isdigit(c) || c == '.')
        {
            temp += c;
        }
        else
        {
            if (temp != "")
            {
                tokens.push_back(temp);
                temp = "";
            }
            tokens.push_back(string(1, c));
        }
    }
    if (temp != "")
        tokens.push_back(temp);
    return tokens;
}

double infixEval(string expr)
{
    vector<string> tokens = split(expr);
    stack<double> values;
    stack<string> ops;

    cout << "Expression: \"" << expr << "\"" << endl;

    for (string t : tokens)
    {
        cout << "Token: " << t << endl;

        if (isdigit(t[0]))
        {
            values.push(stod(t));
        }
        else if (t == "(" || t == "{" || t == "[")
        {
            ops.push(t);
        }
        else if (t == ")" || t == "}" || t == "]")
        {
            while (!ops.empty() && !(ops.top() == "(" || ops.top() == "{" || ops.top() == "["))
            {
                string op = ops.top();
                ops.pop();
                double b = values.top();
                values.pop();
                double a = values.top();
                values.pop();
                values.push(apply(a, b, op));
            }
            ops.pop();
        }
        else if (isOperator(t))
        {
            while (!ops.empty() && precedence(ops.top()) >= precedence(t))
            {
                string op = ops.top();
                ops.pop();
                double b = values.top();
                values.pop();
                double a = values.top();
                values.pop();
                values.push(apply(a, b, op));
            }
            ops.push(t);
        }
    }

    while (!ops.empty())
    {
        string op = ops.top();
        ops.pop();
        double b = values.top();
        values.pop();
        double a = values.top();
        values.pop();
        values.push(apply(a, b, op));
    }

    return values.top();
}

double postfixEval(string expr)
{
    vector<string> tokens = split(expr);
    stack<double> st;

    cout << "Expression: \"" << expr << "\"" << endl;

    for (string t : tokens)
    {
        cout << "Token: " << t << endl;

        if (isdigit(t[0]))
        {
            st.push(stod(t));
        }
        else if (isOperator(t))
        {
            double b = st.top();
            st.pop();
            double a = st.top();
            st.pop();
            st.push(apply(a, b, t));
        }
    }
    return st.top();
}

double prefixEval(string expr)
{
    vector<string> tokens = split(expr);
    reverse(tokens.begin(), tokens.end());
    stack<double> st;

    cout << "Expression: \"" << expr << "\"" << endl;

    for (string t : tokens)
    {
        cout << "Token: " << t << endl;

        if (isdigit(t[0]))
        {
            st.push(stod(t));
        }
        else if (isOperator(t))
        {
            double a = st.top();
            st.pop();
            double b = st.top();
            st.pop();
            st.push(apply(a, b, t));
        }
    }
    return st.top();
}

int main()
{

    cout << "\n=== Expression Evaluator ===" << endl;
    cout << "Supported Notations: infix, postfix, prefix\n"
         << endl;

    cout << "Examples:" << endl;
    cout << "  Infix:   3 * (2 + 4) - (5 - 2)" << endl;
    cout << "  Postfix: 2 3 4 + * 5 2 - -" << endl;
    cout << "  Prefix:  - * 3 + 2 4 - 5 2\n"
         << endl;

    string type, expr;
    double result;

    cout << "Enter notation type (infix/postfix/prefix): ";
    cin >> type;

    cout << "Enter expression (with spaces between tokens): ";
    cin.ignore();
    getline(cin, expr);

    if (type == "infix")
        result = infixEval(expr);
    else if (type == "postfix")
        result = postfixEval(expr);
    else if (type == "prefix")
        result = prefixEval(expr);
    else
    {
        cout << "Invalid type!\n";
        return 0;
    }

    cout << "\nFinal Result: " << result << endl;
    return 0;
}
