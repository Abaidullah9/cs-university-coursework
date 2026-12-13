#include <iostream>
using namespace std;

string key = "GYBNQKURP";  
string plaintext = "ACT";  

int determinant(int array[3][3]) {
    int det = array[0][0] * (array[1][1] * array[2][2] - array[1][2] * array[2][1]) -
              array[0][1] * (array[1][0] * array[2][2] - array[1][2] * array[2][0]) +
              array[0][2] * (array[1][0] * array[2][1] - array[1][1] * array[2][0]);

    det = det % 26;
    if (det < 0)
        det += 26;

    return det;
}

int cofactor(int matrix[3][3], int row, int col) {
    int subMatrix[2][2];
    int r = 0, c = 0;

    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) {
            if (i != row && j != col) {
                subMatrix[r][c] = matrix[i][j];
                c++;
                if (c == 2) {
                    c = 0;
                    r++;
                }
            }
        }
    }
    return (subMatrix[0][0] * subMatrix[1][1] - subMatrix[0][1] * subMatrix[1][0]);
}

void adjoint(int matrix[3][3], int adj[3][3]) {
    int sign = 1;
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) {
            adj[j][i] = sign * cofactor(matrix, i, j); 
            sign = -sign;
        }
    }
}

int modInverse(int a, int m) {
    a = a % m;
    for (int x = 1; x < m; x++) {
        if ((a * x) % m == 1)
            return x;
    }
    return -1; 
}

void decryption(int array[3][3], int array2[3][1]) {
    int det = determinant(array);
    int invDet = modInverse(det, 26);
    
    if (invDet == -1) {
        cout << "Inverse of determinant doesn't exist." << endl;
        return;
    }

    int adj[3][3];
    adjoint(array, adj);

    int inverseMatrix[3][3];
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) {
            inverseMatrix[i][j] = (invDet * adj[i][j]) % 26;
            if (inverseMatrix[i][j] < 0)
                inverseMatrix[i][j] += 26; 
        }
    }

    int decryptedText[3][1] = {0};
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) {
            decryptedText[i][0] += inverseMatrix[i][j] * array2[j][0];
        }
    }

    cout << "Decrypted message: ";
    for (int i = 0; i < 3; i++) {
        cout << char((decryptedText[i][0] % 26) + 'A');
    }
    cout << endl;
}

void hill_cipher(string key, string plaintext) {
    if (key.length() % plaintext.length() != 0) {
        cout << "Invalid key length. Key must be 9 characters long." << endl;
        return;
    }

    int array1[3][3];
    int array2[3][1];

    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) {
            array1[i][j] = key[i * 3 + j] - 'A';
        }
    }

    for (int i = 0; i < 3; i++) {
        array2[i][0] = plaintext[i] - 'A';
    }

    int array[3][1] = {0};
    for (int i = 0; i < 3; i++) {
        for (int k = 0; k < 3; k++) {
            array[i][0] += array1[i][k] * array2[k][0];
        }
    }

    cout << "Ciphertext: ";
    for (int i = 0; i < 3; i++) {
        cout << char((array[i][0] % 26) + 'A');
    }
    cout << endl;

    decryption(array1, array); 
}

int main() {
    hill_cipher(key, plaintext);
    return 0;
}
