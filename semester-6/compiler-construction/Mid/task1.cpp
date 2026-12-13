#include <iostream>
#include <thread>
#include <mutex>
#include <condition_variable>
#include <sstream>
#include <cstring>
#include <chrono>
#include<cctype>
#include<set>
#include<vector>
#include<fstream>


using namespace std;

const int SIZE = 100;
char bufferA[SIZE], bufferB[SIZE];

bool BufferA_is_ready = false;
bool BufferB_is_ready = false;
bool stopProgram = false;

const int BUFFER_SIZE = 4096;
char buffer[2][BUFFER_SIZE];
int buf_idx = 0;
int forward_ptr = 0;
bool eof_reached = false;

void load_buffer(ifstream &fin, int index)
{
    if (eof_reached)
    {
        buffer[index][0] = '\0';
        return;
    }
    fin.read(buffer[index], BUFFER_SIZE);
    int bytes_read = fin.gcount();
    if (bytes_read < BUFFER_SIZE)
    {
        buffer[index][bytes_read] = '\0'; 
        eof_reached = true;
    }
}
mutex mtx;
condition_variable cv;
void lexical(string code)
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

void process_data(char *buffer, string bufferName)
{
    stringstream ss(buffer);
    string word;

    cout << "\n[Consumer] Processing " << bufferName << endl;
    cout << "Words: ";

    while (ss >> word)
    {
        cout << "[" << word << "] ";
    }
    cout << endl;
}

void consumer()
{
    while (true)
    {
        unique_lock<mutex> lock(mtx);

        cv.wait(lock, []
                { return BufferA_is_ready || BufferB_is_ready || stopProgram; });

        if (stopProgram && !BufferA_is_ready && !BufferB_is_ready)
            break;

        if (BufferA_is_ready)
        {
            process_data(bufferA, "Buffer A");
            BufferA_is_ready = false;
        }
        else if (BufferB_is_ready)
        {
            process_data(bufferB, "Buffer B");
            BufferB_is_ready = false;
        }

        cv.notify_all();
    }
}

void producer()
{
    string input;
    bool useA = true;

    while (true)
    {
        cout << "\nEnter code (q to quit): ";
        getline(cin, input);

        if (input == "q")
        {
            lock_guard<mutex> lock(mtx);
            stopProgram = true;
            cv.notify_all();
            break;
        }

        unique_lock<mutex> lock(mtx);

        cv.wait(lock, [&]
                { return (useA && !BufferA_is_ready) ||
                         (!useA && !BufferB_is_ready); });

        if (useA)
        {
            strncpy(bufferA, input.c_str(), SIZE - 1);
            bufferA[SIZE - 1] = '\0';
            BufferA_is_ready = true;
            cout << "[Producer] Stored in Buffer A" << endl;
        }
        else
        {
            strncpy(bufferB, input.c_str(), SIZE - 1);
            bufferB[SIZE - 1] = '\0';
            BufferB_is_ready = true;
            cout << "[Producer] Stored in Buffer B" << endl;
        }

        useA = !useA; 
        cv.notify_all();
        this_thread::sleep_for(chrono::milliseconds(50));
    }
}

int main()

{
    
    cout << "--- Double Buffering System ---" << endl;
    ifstream fin("input.txt");
    ofstream fout("output.txt");

    if (!fin.is_open())
    {
        cout << "Error opening input.txt" << endl;
        return 1;
    }

    
    
    solveProblem2();

    fin.close();
    fout.close();
    cout << "Integer literals written using Double Buffer." << endl;

    thread producerThread(producer);
    thread consumerThread(consumer);

    producerThread.join();
    consumerThread.join();

    cout << "\nProgram exited successfully." << endl;
    return 0;
}