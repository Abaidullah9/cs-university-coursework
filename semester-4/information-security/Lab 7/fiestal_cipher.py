def convert_to_ascii(text):
    ascii_text = []
    for i in range(len(text)):
        ascii_text.append(ord(text[i]))
    return ascii_text
def convert_ascii_to_binary(ascii_text):
    binary_text = []
    for i in range(len(ascii_text)):
        binary_text.append(format(ascii_text[i], '08b'))
    return binary_text
def convert_binary_to_ascii(binary_text):
    ascii_text = []
    for i in range(len(binary_text)):
        ascii_text.append(chr(int(binary_text[i], 2)))
    return ascii_text
def convert_ascii_to_text(ascii_text):
    text = ''
    for i in range(len(ascii_text)):
        text = text + ascii_text[i]
    return text
def exor(a,b):
    temp = "" 
    for i in range(n): 
        if (a[i] == b[i]):
            temp += "0"
        else: 
            temp += "1"
    return temp 
text = input("Enter the text: ")
key = input("Enter the key: ")
ascii_text = convert_to_ascii(text)
ascii_key = convert_to_ascii(key)
binary_text = convert_ascii_to_binary(ascii_text)
binary_key = convert_ascii_to_binary(ascii_key)
n = len(binary_text[0])
cipher = []
for i in range(len(binary_text)):
    cipher.append(exor(binary_text[i], binary_key[i%len(binary_key)]))
cipher_text = convert_binary_to_ascii(cipher)
cipher_text = convert_ascii_to_text(cipher_text)
print("Cipher Text: ", cipher_text)
ascii_cipher = convert_to_ascii(cipher_text)
binary_cipher = convert_ascii_to_binary(ascii_cipher)
plain = []
for i in range(len(binary_cipher)):
    plain.append(exor(binary_cipher[i], binary_key[i%len(binary_key)]))
plain_text = convert_binary_to_ascii(plain)
plain_text = convert_ascii_to_text(plain_text)


 