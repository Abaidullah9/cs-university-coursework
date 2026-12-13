from flask import Flask, render_template, request, redirect, url_for, session
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import base64
import mysql.connector
from functools import wraps

app = Flask(__name__)
app.secret_key = 'hello'  

# Database configuration
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="smart_card"
    )

# Login required decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route("/", methods=["GET"])
def home():
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM smart_card WHERE username = %s AND password = %s", (username, password))
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if user:
            session['username'] = username
            session['aes_key'] = user['aes_key']
            return redirect(url_for('dashboard'))
        else:
            error = "Invalid username or password."

    return render_template("login.html", error=error)

@app.route("/dashboard", methods=["GET", "POST"])
@login_required
def dashboard():
    encrypted_msg = ""
    decrypted_msg = ""
    error = None

    if request.method == "POST":
        action = request.form.get("action")
        key = session['aes_key'].encode("utf-8")
        key = key[:16].ljust(16, b'0') 

        try:
            if action == "encrypt":
                message = request.form.get("message")
                if message:
                    cipher = AES.new(key, AES.MODE_ECB)
                    padded = pad(message.encode(), AES.block_size)
                    encrypted_bytes = cipher.encrypt(padded)
                    encrypted_msg = base64.b64encode(encrypted_bytes).decode()

            elif action == "decrypt":
                encrypted_input = request.form.get("encrypted")
                if encrypted_input:
                    cipher = AES.new(key, AES.MODE_ECB)
                    decoded = base64.b64decode(encrypted_input)
                    decrypted_msg = unpad(cipher.decrypt(decoded), AES.block_size).decode()

        except Exception as e:
            error = f"Encryption/Decryption Error: {str(e)}"

    return render_template("dashboard.html",
                         encrypted_msg=encrypted_msg,
                         decrypted_msg=decrypted_msg,
                         error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == "__main__":
    app.run(debug=True)