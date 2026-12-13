from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
import base64
import random
import os

key = bytes([random.randint(0, 255) for _ in range(8)])
Crypto = DES.new(key, DES.MODE_ECB)

def encrypt(plain_text):
    padded_text = pad(plain_text.encode(), DES.block_size)
    encrypted_text = Crypto.encrypt(padded_text)
    encoded_encrypted_text = base64.b64encode(encrypted_text).decode()
    return encoded_encrypted_text

def decrypt(encrypted_text):
    decoded_encrypted_text = base64.b64decode(encrypted_text)
    decrypted_text = Crypto.decrypt(decoded_encrypted_text)
    unpadded_text = unpad(decrypted_text, DES.block_size).decode()
    return unpadded_text

if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    while True:
        filename = input("Enter the file name  ")
            
        file_path = os.path.join(script_dir, filename)
        
        try:
            with open(file_path, "r", encoding='utf-8') as f:
                message = f.read().strip()
                if not message:
                    print("File is empty")
                    continue
                print(f"Original text: {message}")
                
                encrypted = encrypt(message)
                print(f"Encrypted text: {encrypted}")
                
                decrypted = decrypt(encrypted)
                print(f"Decrypted text: {decrypted}")
                
        except FileNotFoundError:
            print(f"Error: File '{filename}' not found in {script_dir}")
        except Exception as e:
            print(f"Error: {str(e)}")