#include<iostream>
#include<string>
using namespace std;

string vc(string ct) {
    string alphabet = "abcdefghijklmnopqrstuvwxyz";
    int maxFrequency = 0;
    char mostFrequentChar = ' ';
    for (int i = 0; i < 26; i++) {
        int frequency = 0;
        for (int j = 0; j < ct.length(); j++) {
            if (ct[j] == alphabet[i]) {
                frequency++;
            }
        }
        if (frequency > maxFrequency) {
            maxFrequency = frequency;
            mostFrequentChar = alphabet[i];
        }
    }
    int shift = alphabet.find(mostFrequentChar) - alphabet.find('e');
    string pt = "";
    for (char c : ct) {
        int index = alphabet.find(c);
        pt += alphabet[(index - shift + 26) % 26];
    }
    return pt;
}

string rfc(string ct) {
    int size = ct.length();
    for (int rails = 2; rails <= size; rails++) {
        string pt = "";
        int railSize = size / rails;
        for (int i = 0; i < rails; i++) {
            for (int j = 0; j < railSize; j++) {
                pt += ct[i + j * rails];
            }
        }
        bool isValid = true;
        for (char c : pt) {
            if (c < 'a' || c > 'z' && c != ' ') {
                isValid = false;
                break;
            }
        }
        if (isValid) {
            return pt;
        }
    }
    return "";
}

string rcc(string ct) {
    int size = ct.length();
    int rows = (int)sqrt(size);
    if (rows * rows != size) {
        return "";
    }
    string pt = "";
    for (int col = 0; col < rows; col++) {
        for (int row = 0; row < rows; row++) {
            pt += ct[row * rows + col];
        }
    }
    return pt;
}

string decryptMessage(string ct) {
    string pt = vc(ct);
    bool isValid = true;
    for (char c : pt) {
        if (c < 'a' || c > 'z' && c != ' ') {
            isValid = false;
            break;
        }
    }
    if (!isValid) {
        pt = rfc(ct);
        if (pt == "") {
            pt = rcc(ct);
        }
    }
    return pt;
}

int main() {
    string ct;
    cout << "Enter the encrypted message: ";
    getline(cin, ct);
    string pt = decryptMessage(ct);
    cout << "Decrypted message: " << pt << endl;
    return 0;
}