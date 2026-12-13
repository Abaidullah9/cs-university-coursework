#include <iostream>
using namespace std;

int main()
{
    char array1[] = {'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'};
    char array2[] = {'Z', 'Y', 'X', 'W', 'V', 'U', 'T', 'S', 'R', 'Q', 'P', 'O', 'N', 'M', 'L', 'K', 'J', 'I', 'H', 'G', 'F', 'E', 'D', 'C', 'B', 'A'};
    string plain_text = "HELLO";
    string cipher_text = "";
    string decrypted_text = "";
    for (int i = 0; i < plain_text.length(); i++)
    {
        for (int j = 0; j < 26; j++)
        {
            if (plain_text[i] == array1[j])
            {
                cipher_text += array2[j];
            }
        }
    }
    cout << "Cipher text: " << cipher_text << endl;
    for (int i = 0; i < cipher_text.length(); i++)
    {
        for (int j = 0; j < 26; j++)
        {
            if (cipher_text[i] == array2[j])
            {
                decrypted_text += array1[j];
                break;
            }
        }
    }
    cout << "Decrypted text: " << decrypted_text << endl;

}