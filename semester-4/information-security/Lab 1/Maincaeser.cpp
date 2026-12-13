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

    string encrypted = "";
    for (int i = 0; i < input.length(); i++)
    {
        char c = input[i];
        if (c >= 'a' && c <= 'z')
        {
            int pos = c - 'a';
            pos = (pos + key) % 26;
            encrypted += 'a' + pos;
        }
        else if (c >= 'A' && c <= 'Z')
        {
            int pos = c - 'A';
            pos = (pos + key) % 26;
            encrypted += 'A' + pos;
        }
        else
        {
            encrypted += c;
        }
    }

    cout << "Encrypted String: " << encrypted << endl;
    string Decrypted = "";
    for (int i = 0; i < input.length(); i++)
    {
        char c = encrypted[i];
        if (c >= 'a' && c <= 'z')
        {
            int pos = c - 'a';
            pos = (pos - key) % 26;
            Decrypted += 'a' + (pos + 26) % 26;
        }
        else if (c >= 'A' && c <= 'Z')
        {
            int pos = c - 'A';
            pos = (pos - key) % 26;
            Decrypted += 'A' + (pos + 26) % 26;
        }
        else
        {
            Decrypted += c;
        }
    }
    cout << "Decrypted String: " << Decrypted << endl;

    return 0;
}