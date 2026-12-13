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
            if (ch == '/')
                state = 1;
            break;

        case 1:
            if (ch == '\0')
                return;
            if (ch == '*')
            {
                state = 2;
            }
            else
            {
                state = 0;
                retract(); 
                continue;
            }
            break;

        case 2:
            if (ch == '\0')
                return; 
            if (ch == '*')
            {
                state = 3;
            }
            else
            {
                lexeme = lexeme + ch;
            }
            break;

        case 3:
            if (ch == '\0')
                return;
            if (ch == '/')
            {
                fout << "< MLC,\n"
                     << lexeme << "\n>\n";
                state = 0;
                lexeme = "";
            }
            else if (ch == '*')
            {
                lexeme = lexeme + ch;
            }
            else
            {
                lexeme = lexeme + '*' + ch;
                state = 2;
            }
            break;
        }
    }
}

int main()
{
    ifstream fin("input1.txt");
    ofstream fout("output1.txt");

    if (!fin.is_open())
    {
        cout << "Error opening input.txt" << endl;
        return 1;
    }

    lexical(fin, fout);

    fin.close();
    fout.close();
    cout << "Multiline comments written using Double Buffer." << endl;
    return 0;
}