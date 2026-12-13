#include <iostream>
#include <string>
#include <cctype>

using namespace std;

void solveProblem1(string text) {
    cout << "Extracted words: ";

    string current_word = "";
    bool in_word = false;
    bool starts_with_target = false;

    for (char c : text) {
        if (isalnum(c)) {
            if (!in_word) {
                in_word = true;
                char lower_c = tolower(c);
                if (lower_c == 't' || lower_c == 'm') {
                    starts_with_target = true;
                } else {
                    starts_with_target = false;
                }
            }
            if (starts_with_target) {
                current_word += c;
            }
        } else {
            if (in_word && starts_with_target) {
                cout << current_word << " ";
            }
            in_word = false;
            current_word = "";
        }
    }
    
    if (in_word && starts_with_target) {
         cout << current_word;
    }
    cout << "\n\n";
}

int main() {
    string text = "The tall man made a tiny tent on the mountain. This morning, "
                   "the traveler and his team moved through the thick forest. "
                   "They took many tools with them, including a telescope and maps. "
                   "The temperature dropped as they reached the misty terrain. "
                   "Their mission was to test the new tracking equipment. "
                   "Many mistakes were made along the trail, but they made progress. "
                   "The tent provided temporary shelter throughout the tough journey.";

    solveProblem1(text);
    return 0;
}