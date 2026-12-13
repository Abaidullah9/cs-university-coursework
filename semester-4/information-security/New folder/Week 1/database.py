
import mysql.connector
def get_db_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',  # default XAMPP username
        password='',  # default XAMPP password is empty
        database='smart_card'
    )

def get_user_by_credentials(username, password):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s", (username, password))
    user = cursor.fetchone()
    cursor.close()
    conn.close()
    return user

def get_user_aes_key(username):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT aes_key FROM users WHERE username = %s", (username,))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result['aes_key'] if result else None