from flask import Flask, render_template, request, jsonify, session
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import base64
import database

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Change this for production

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    
    user = database.get_user_by_credentials(username, password)
    
    if user:
        session['username'] = username
        session['logged_in'] = True
        return jsonify({'success': True, 'message': 'Login successful'})
    else:
        return jsonify({'success': False, 'message': 'Invalid credentials'})

@app.route('/encrypt', methods=['POST'])
def encrypt():
    if not session.get('logged_in'):
        return jsonify({'success': False, 'message': 'Not logged in'})
    
    message = request.form['message']
    username = session['username']
    aes_key = database.get_user_aes_key(username)
    
    if not aes_key:
        return jsonify({'success': False, 'message': 'User AES key not found'})
    
    try:
        # Convert the stored key from base64 to bytes
        key = base64.b64decode(aes_key)
        cipher = AES.new(key, AES.MODE_CBC)
        ct_bytes = cipher.encrypt(pad(message.encode('utf-8'), AES.block_size))
        iv = base64.b64encode(cipher.iv).decode('utf-8')
        ct = base64.b64encode(ct_bytes).decode('utf-8')
        
        return jsonify({
            'success': True,
            'encrypted': iv + ':' + ct,
            'message': 'Encryption successful'
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/decrypt', methods=['POST'])
def decrypt():
    if not session.get('logged_in'):
        return jsonify({'success': False, 'message': 'Not logged in'})
    
    encrypted_data = request.form['encrypted']
    username = session['username']
    aes_key = database.get_user_aes_key(username)
    
    if not aes_key:
        return jsonify({'success': False, 'message': 'User AES key not found'})
    
    try:
        # Split IV and ciphertext
        iv, ct = encrypted_data.split(':')
        key = base64.b64decode(aes_key)
        iv = base64.b64decode(iv)
        ct = base64.b64decode(ct)
        
        cipher = AES.new(key, AES.MODE_CBC, iv)
        pt = unpad(cipher.decrypt(ct), AES.block_size).decode('utf-8')
        
        return jsonify({
            'success': True,
            'decrypted': pt,
            'message': 'Decryption successful'
        })
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

if __name__ == '__main__':
    app.run(debug=True)