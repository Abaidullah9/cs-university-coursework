#include <iostream>
#include <string>
#include <fstream>
using namespace std;

namespace Lexer
{
    bool hasFloatLiteral(const string &line)
    {
        for (size_t i = 0; i < line.size(); ++i)
        {
            if (isdigit(line[i]))
            {
                size_t j = i;
                while (j < line.size() && isdigit(line[j]))
                    ++j;
                if (j < line.size() && line[j] == '.')
                {
                    size_t k = j + 1;
                    if (k < line.size() && isdigit(line[k]))
                    {
                        while (k < line.size() && isdigit(line[k]))
                            ++k;
                        return true;
                    }
                }
            }
        }
        return false;
    }
    void printFloatLiteralsFromFile(const string &inputFile, const string &outputFile)
    {
        ifstream fin(inputFile);
        ofstream fout(outputFile);
        if (!fin.is_open())
        {
            cout << "Error opening " << inputFile << endl;
            return;
        }
        string line;
        while (getline(fin, line))
        {
            if (hasFloatLiteral(line))
            {
                size_t first_char = line.find_first_not_of(" \t");
                string trimmed_line = (first_char != string::npos) ? line.substr(first_char) : line;
                fout << "< FL, " << trimmed_line << endl;
            }
        }
        fin.close();
        fout.close();
    }
}

int main()
{
    Lexer::printFloatLiteralsFromFile("input2.txt", "output2.txt");
    return 0;
}