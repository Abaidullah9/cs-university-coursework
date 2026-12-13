#include <iostream>
using namespace std;

int main()
{
    string input;
    cout << "Enter String You Want to Encrypt: ";
    getline(cin, input);
    int key;
    cout << "Enter Key: ";
    cin >> key;
    for (int i = 0; i < input.length(); i++)
    {

        if (input[i] >= 'a' && input[i] <= 'z')
        {
            input[i] = (input[i] - 'a' + key) % 26 + 'a';
        }
        else if (input[i] >= 'A' && input[i] <= 'Z')
        {
            input[i] = (input[i] - 'A' + key) % 26 + 'A';
        }
    }
    string encrypted = input;
    for (int i = 0; i < encrypted.length(); i++)
    {

        if (encrypted[i] >= 'a' && encrypted[i] <= 'z')
        {
            encrypted[i] = (encrypted[i] - 'a' - key) % 26 + 'a';
        }
        else if (encrypted[i] >= 'A' && encrypted[i] <= 'Z')
        {
            encrypted[i] = (encrypted[i] - 'A' - key) % 26 + 'A';
        }
    }
    cout << "Encrypted String: " << input << endl;
    cout << "Decrypted String: " << encrypted << endl;

    return 0;
}