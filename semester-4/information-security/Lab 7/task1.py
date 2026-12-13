def convert_int_to_binary(num):
    return format(num, '08b')

def exor_func(a, b):
    result = ''
    for i in range(len(a)):
        if a[i] == b[i]:
            result += '0'
        else:
            result += '1'
    return result

def and_func(a, b):
    result = ''
    for i in range(len(a)+1):
        if a[i] == '1' and b[i] == '1':
            result += '1'
        else:
            result += '0'
    return result

def binary_to_string(binary):
    string = ''
    for i in range(0, len(binary), 8):
        string += chr(int(binary[i:i+8], 2))
    return string

def feistel_round(L, R, K):
    new_L = exor_func(L, and_func(R, K))
    return R, new_L

def feistel_cipher(plaintext):
    print("Plain Text:", plaintext)
    plaintext_bin = ''
    for char in plaintext:
        plaintext_bin += format(ord(char), '08b')
    n = len(plaintext_bin) // 2
    L, R = plaintext_bin[0:n], plaintext_bin[n:]
    K1, K2 = convert_int_to_binary(4), convert_int_to_binary(7)
    
    # Encryption
    L, R = feistel_round(L, R, K1)
    L, R = feistel_round(L, R, K2)
    cipher_bin = L + R
    cipher_text = binary_to_string(cipher_bin)
    print("Cipher Text:", cipher_text)
    
    # Decryption
    L, R = feistel_round(L, R, K2)
    L, R = feistel_round(L, R, K1)
    decrypted_bin = L + R
    decrypted_text = binary_to_string(decrypted_bin)
    print("Decrypted Plain Text:", decrypted_text)

feistel_cipher("AB")