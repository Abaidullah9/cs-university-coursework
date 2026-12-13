#include <iostream>
#include <fstream>
using namespace std;
void functionality(string input, string output)
{
    ifstream fin(input);
    ofstream fout(output);
    if (!fin)
    {
        cout << "Error opening input file!" << endl;
        return;
    }
    if (!fout)
    {
        cout << "Error opening output file!" << endl;
        return;
    }
    char ch;
    int wordcount = 0;
    int linecount = 0;
    int charcount = 0;
    bool inword = false;
    while (fin.get(ch))
    {
        charcount++;
        if (ch == '\n')
        {
            linecount++;
        }
        if (isspace(ch))
        {
            inword = false;
        }
        else
        {
            if (inword == false)
            {
                wordcount++;
                inword = true;
            }
        }
    }
    if (charcount > 0 && ch != '\n')
    {
        linecount++;
    }
    
    fout << "Lines:      " << linecount << endl;
    fout << "Words:      " << wordcount << endl;
    fout << "Characters: " << charcount << endl;

    fin.close();
    fout.close();

}
int main()
{
    string infile = "text.txt";
    string outfile = "output.txt";
    functionality(infile, outfile);
}