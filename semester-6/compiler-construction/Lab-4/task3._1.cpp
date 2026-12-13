#include <iostream>
#include <string>
#include <vector>
#include <regex>

namespace Lexer {
    void printFloatLiterals() {
        using namespace std;
        vector<string> sample_code = {
            "int main () {",
            "    int a , b ;",
            "    a = 23.4 ;",
            "}"
        };
        regex float_pattern("\\d+\\.\\d+");
        for (const string& line : sample_code) {
            if (regex_search(line, float_pattern)) {
                size_t first_char = line.find_first_not_of(" \t");
                string trimmed_line = (first_char != string::npos) ? line.substr(first_char) : line;
                cout << "< FL, " << trimmed_line << endl;
            }
        }
    }
}

int main() {
    Lexer::printFloatLiterals();
    return 0;
}