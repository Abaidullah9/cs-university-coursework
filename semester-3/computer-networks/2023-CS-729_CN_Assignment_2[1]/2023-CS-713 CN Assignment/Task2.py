import socket
import os
import threading

MAX_FILE_SIZE = 10 * 1024 * 1024  

def handle_client_connection(client_socket):
    try:
        file_size = int(client_socket.recv(1024).decode())

        if file_size > MAX_FILE_SIZE:
            client_socket.sendall(b"Error: File size exceeds the limit.")
            print(f"Client tried to upload a file of size {file_size} bytes, which exceeds the limit.")
            return

        received_data = b""
        while len(received_data) < file_size:
            chunk = client_socket.recv(1024)
            if not chunk:
                break
            received_data += chunk

        with open("received_file", "wb") as file:
            file.write(received_data)
        print("File received and saved successfully.")
        client_socket.sendall(b"File uploaded successfully.")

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
        
        threading.Thread(target=handle_client_connection, args=(client_socket,)).start()

def create_client_socket():
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect(('localhost', 12345))

        file_path = input("Enter the path of the file to upload: ")

        if not os.path.exists(file_path):
            print("Error: File does not exist.")
            return

        file_size = os.path.getsize(file_path)
        client_socket.sendall(str(file_size).encode())

        with open(file_path, "rb") as file:
            while chunk := file.read(1024):
                client_socket.sendall(chunk)

        server_response = client_socket.recv(1024).decode()
        if server_response:
            print(server_response)

    except Exception as e:
        print(f"Error occurred: {e}")
    finally:
        client_socket.close()

def main():
    server_thread = threading.Thread(target=start_server, daemon=True)
    server_thread.start()

    threading.Event().wait(1)

    create_client_socket()

if __name__ == "__main__":
    main()
