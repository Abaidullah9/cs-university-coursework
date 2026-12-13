pc1 = [
    57, 49, 41, 33, 25, 17, 9,
    1, 58, 50, 42, 34, 26, 18, 
    10, 2, 59, 51, 43, 35, 27, 
    19, 11, 3, 60, 52, 44, 36,
    63, 55, 47, 39, 31, 23, 15, 
    7, 62, 54, 46, 38, 30, 22, 
    14, 6, 61, 53, 45, 37, 29, 
    21, 13, 5, 28, 20, 12, 4
]
pc2 = [
    14, 17, 11, 24, 1, 5, 3,
    28, 15, 6, 21, 10, 23, 19,
    12, 4, 26, 8, 16, 7, 27, 
    20, 13, 2, 41, 52, 31, 37,
    47, 55, 30, 40, 51, 45, 33,
    48, 44, 49, 39, 56, 34, 53,
    46, 42, 50, 36, 29, 32
]
ip1 = [
    58, 50, 42, 34, 26, 18, 10, 2,
    60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6,
    64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17, 9, 1,
    59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5,
    63, 55, 47, 39, 31, 23, 15, 7
]
ebit = [
    32, 1, 2, 3, 4, 5,
    4, 5, 6, 7, 8, 9,
    8, 9, 10, 11, 12, 13,
    12, 13, 14, 15, 16, 17,
    16, 17, 18, 19, 20, 21,
    20, 21, 22, 23, 24, 25,
    24, 25, 26, 27, 28, 29,
    28, 29, 30, 31, 32, 1
]
p_table = [
    16, 7, 20, 21,
    29, 12, 28, 17,
    1, 15, 23, 26,
    5, 18, 31, 10,
    2, 8, 24, 14,
    32, 27, 3, 9,
    19, 13, 30, 6,
    22, 11, 4, 25
]
ip1_inv = [
    40, 8, 48, 16, 56, 24, 64, 32,
    39, 7, 47, 15, 55, 23, 63, 31,
    38, 6, 46, 14, 54, 22, 62, 30,
    37, 5, 45, 13, 53, 21, 61, 29,
    36, 4, 44, 12, 52, 20, 60, 28,
    35, 3, 43, 11, 51, 19, 59, 27,
    34, 2, 42, 10, 50, 18, 58, 26,
    33, 1, 41, 9, 49, 17, 57, 25
]
def permute(data, table):
    return [data[i - 1] for i in table]

def left_shift(key, n):
    return key[n:] + key[:n]

def xor(a, b):
    return [a[i] ^ b[i] for i in range(len(a))]

def f_function(right, key):
    expanded_right = permute(right, ebit)
    xored = xor(expanded_right, key)
    return permute(xored, p_table)

def generate_round_keys(key):
    key = permute(key, pc1)
    left_key, right_key = key[:28], key[28:]
    shift_schedule = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]
    round_keys = []
    for shift in shift_schedule:
        left_key = left_shift(left_key, shift)
        right_key = left_shift(right_key, shift)
        round_keys.append(permute(left_key + right_key, pc2))
    return round_keys

def des_encrypt(message, key):
    round_keys = generate_round_keys(key)
    message = permute(message, ip1)
    left, right = message[:32], message[32:]
    for i in range(16):
        left, right = right, xor(left, f_function(right, round_keys[i]))
    cipher_text = permute(right + left, ip1_inv)
    return cipher_text

def des_decrypt(cipher_text, key):
    round_keys = generate_round_keys(key)[::-1]
    message = permute(cipher_text, ip1)
    left, right = message[:32], message[32:]
    for i in range(16):
        left, right = right, xor(left, f_function(right, round_keys[i]))
    decrypted_message = permute(right + left, ip1_inv)
    return decrypted_message

key = '0001001100110100010101110111100110011011101111001101111111110001'
message = '0000000100100011010001010110011110001001101010111100110111101111'
key = [int(bit) for bit in key]
message = [int(bit) for bit in message]
cipher_text = des_encrypt(message, key)
decrypted_message = des_decrypt(cipher_text, key)
print("Message: ", "".join(map(str, message)))
print("Cipher Text: ", "".join(map(str, cipher_text)))
print("Decrypted Message: ", "".join(map(str, decrypted_message)))
