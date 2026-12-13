import socket
import os
import threading

MAX_FILE_SIZE = 10 * 1024 * 1024
SECRET_PASSWORD = "securepassword" 

def handle_client_connection(client_socket):
    try:
        password = client_socket.recv(1024).decode()
        
        if password != SECRET_PASSWORD:
            client_socket.sendall(b"Error: Incorrect password.")
            print("Client authentication failed.")
            client_socket.close()
            return
        
        print("Client authenticated successfully.")

        command = client_socket.recv(1024).decode()

        if command.startswith('DOWNLOAD'):
            file_name = command.split(' ')[1]
            
            if not os.path.exists(file_name):
                client_socket.sendall(b"Error: File not found.")
                return

            file_size = os.path.getsize(file_name)
            client_socket.sendall(str(file_size).encode())

            with open(file_name, 'rb') as file:
                total_sent = 0
                while (chunk := file.read(1024)):
                    client_socket.sendall(chunk)
                    total_sent += len(chunk)
                    progress = (total_sent / file_size) * 100
                    print(f"Progress: {progress:.2f}%")

            print(f"File '{file_name}' sent successfully.")
        else:
            client_socket.sendall(b"Invalid command.")
    
    except Exception as e:
        print(f"Error occurred while handling client: {e}")
    finally:
        client_socket.close()

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('localhost', 12345))
    server_socket.listen(5)
    print("Server listening on port 12345...")

    while True:
        client_socket, addr = server_socket.accept()
        print(f"Connection established with {addr}")

        client_thread = threading.Thread(target=handle_client_connection, args=(client_socket,))
        client_thread.start()

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('localhost', 12345))

    password = input("Enter password to authenticate: ")
    client_socket.sendall(password.encode())

    auth_response = client_socket.recv(1024).decode()
    if auth_response != "Error: Incorrect password.":
        print("Authenticated successfully.")
    else:
        print("Authentication failed.")
        client_socket.close()
        return

    file_to_download = input("Enter the filename to download: ")
    client_socket.sendall(f"DOWNLOAD {file_to_download}".encode())

    file_size = int(client_socket.recv(1024).decode())
    if file_size == 0:
        print("Error: File not found.")
        client_socket.close()
        return

    with open(f"downloaded_{file_to_download}", "wb") as file:
        total_received = 0
        while total_received < file_size:
            chunk = client_socket.recv(1024)
            file.write(chunk)
            total_received += len(chunk)
            progress = (total_received / file_size) * 100
            print(f"Download Progress: {progress:.2f}%")

    print(f"File '{file_to_download}' downloaded successfully.")
    client_socket.close()

if __name__ == "__main__":
    choice = input("Run as Server (s) or Client (c): ").lower()
    if choice == 's':
        start_server()
    elif choice == 'c':
        start_client()
