#include <iostream>
#include <string>
using namespace std;
bool identify_if_vigenere_cipher(string ciphertext)
{
    string arr={};
    for (int i = 0; i < ciphertext.length(); i++)
    {
        for (int j = 0; j < ciphertext.length(); j++)
        {
            for (int k = 0; k < ciphertext.length(); k++)
            {
                if (arr[j] == arr[i] && arr[j + k] == arr[i + k])
                {
                    return true;
                }
            }
        }
    }
    return false;
}
bool identify_if_rail_fence_cipher(string ciphertext){
    string arr={};
    return false;
}
bool identify_if_row_column_cipher(string ciphertext){
    string arr={};
return false;
}
int main()
{
    string text;
    cout << "Enter Cipher Text : " << endl;
    getline(cin, text);
    identify_if_vigenere_cipher(text);
    identify_if_rail_fence_cipher(text);
    identify_if_row_column_cipher(text);
    return 0;
}