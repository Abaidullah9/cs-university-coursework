#include <iostream>
#include <fstream>
#include <string>
using namespace std;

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

char get_next_char(ifstream &fin)
{
    char ch = buffer[buf_idx][forward_ptr++];
    if (forward_ptr == BUFFER_SIZE)
    {
        buf_idx = 1 - buf_idx; 
        load_buffer(fin, buf_idx);
        forward_ptr = 0;
    }
    return ch;
}

void retract()
{
    if (forward_ptr == 0)
    {
        buf_idx = 1 - buf_idx;
        forward_ptr = BUFFER_SIZE - 1;
    }
    else
    {
        forward_ptr--;
    }
}

bool is_digit(char ch)
{
    return (ch >= '0' && ch <= '9');
}

bool is_alpha(char ch)
{
    return ((ch >= 'a' && ch <= 'z') || (ch >= 'A' && ch <= 'Z'));
}

void lexical(ifstream &fin, ofstream &fout)
{
    load_buffer(fin, 0); 
    int state = 0;
    char ch = '\0';
    string lexeme = "";

    while (true)
    {
        ch = get_next_char(fin);

        switch (state)
        {
        case 0:
            if (ch == '\0')
                return;
            if (is_alpha(ch))
            {
                state = 2;
            }
            else if (is_digit(ch))
            {
                state = 1;
                lexeme = lexeme + ch;
            }
            break;

        case 1:
            if (is_digit(ch))
            {
                lexeme = lexeme + ch;
            }
            else
            {
                fout << "<IL, " << lexeme << ">\n";
                state = 0;
                lexeme = "";
                retract(); 
                continue;
            }
            break;

        case 2:
            if (is_alpha(ch) || is_digit(ch))
            {
                // Consume identifier characters
            }
            else
            {
                state = 0;
                retract(); // Put the delimiter back
                continue;
            }
            break;
        }
    }
}

int main()
{
    ifstream fin("input.txt");
    ofstream fout("output.txt");

    if (!fin.is_open())
    {
        cout << "Error opening input.txt" << endl;
        return 1;
    }

    lexical(fin, fout);

    fin.close();
    fout.close();
    cout << "Integer literals written using Double Buffer." << endl;
    return 0;
}