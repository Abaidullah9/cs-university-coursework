import socket
import os
import threading

UPLOAD_DIRECTORY = 'uploads'

if not os.path.exists(UPLOAD_DIRECTORY):
    os.makedirs(UPLOAD_DIRECTORY)

def list_files(client_socket):
    files = os.listdir(UPLOAD_DIRECTORY)
    file_list = "\n".join(files)
    client_socket.sendall(file_list.encode())

def handle_client_connection(client_socket):
    try:
        while True:
            command = client_socket.recv(1024).decode().strip()
            if command == 'LIST':
                list_files(client_socket)
            else:
                client_socket.sendall(b"Invalid command.")
    except Exception as e:
        print(f"Error occurred: {e}")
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

        while True:
            command = input("Enter command (LIST): ")
            client_socket.sendall(command.encode())

            if command == 'LIST':
                file_list = client_socket.recv(1024).decode()
                print("Files on server:\n" + file_list)
            else:
                print("Invalid command.")

    except Exception as e:
        print(f"Error occurred: {e}")
    finally:
        client_socket.close()

if __name__ == "__main__":
    choice = input("Enter 'server' to run the server or 'client' to run the client: ").strip().lower()
    if choice == 'server':
        start_server()
    elif choice == 'client':
        create_client_socket()
    else:
        print("Invalid input.")
