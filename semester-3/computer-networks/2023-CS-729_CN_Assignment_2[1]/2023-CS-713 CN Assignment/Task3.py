import socket
import os

MAX_FILE_SIZE = 10 * 1024 * 1024
UPLOAD_DIRECTORY = 'uploads'

if not os.path.exists(UPLOAD_DIRECTORY):
    os.makedirs(UPLOAD_DIRECTORY)

def handle_client_connection(client_socket):
    try:
        file_size = int(client_socket.recv(1024).decode())
        if file_size > MAX_FILE_SIZE:
            client_socket.sendall(b"Error: File size exceeds the limit.")
            print(f"Client tried to upload a file of size {file_size} bytes, which exceeds the limit.")
            return

        file_name = client_socket.recv(1024).decode()
        print(f"Receiving file: {file_name}")

        file_path = os.path.join(UPLOAD_DIRECTORY, file_name)
        counter = 1
        while os.path.exists(file_path):
            file_name = f"{os.path.splitext(file_name)[0]}_{counter}{os.path.splitext(file_name)[1]}"
            file_path = os.path.join(UPLOAD_DIRECTORY, file_name)
            counter += 1

        received_data = b""
        while len(received_data) < file_size:
            chunk = client_socket.recv(1024)
            if not chunk:
                break
            received_data += chunk

        with open(file_path, "wb") as file:
            file.write(received_data)
        print(f"File saved as: {file_path}")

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
        handle_client_connection(client_socket)

if __name__ == "__main__":
    start_server()
