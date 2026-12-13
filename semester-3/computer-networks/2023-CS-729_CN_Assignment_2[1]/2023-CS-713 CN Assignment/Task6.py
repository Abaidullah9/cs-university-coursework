import socket
import os
import threading

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB limit

def handle_client_connection(client_socket):
    try:
        command = client_socket.recv(1024).decode()

        if command.startswith('DOWNLOAD'):
            file_name = command.split(' ')[1]
            file_path = os.path.join('uploads', file_name)

            if os.path.exists(file_path):
                file_size = os.path.getsize(file_path)
                client_socket.sendall(str(file_size).encode())  # Send file size first

                with open(file_path, 'rb') as file:
                    while chunk := file.read(1024):
                        client_socket.sendall(chunk)

                print(f"File '{file_name}' sent to client.")
            else:
                client_socket.sendall(b"Error: File not found.")

        else:
            client_socket.sendall(b"Error: Invalid command.")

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

        while True:
            command = input("Enter command ('DOWNLOAD filename' to download a file, 'exit' to quit): ").strip()

            if command.lower() == 'exit':
                break

            client_socket.sendall(command.encode())

            if command.startswith('DOWNLOAD'):
                file_size = int(client_socket.recv(1024).decode())
                if file_size == 0:
                    print("Error: File not found on server.")
                    continue

                file_name = command.split(' ')[1]
                with open(f"downloaded_{file_name}", 'wb') as file:
                    received_data = b""
                    while len(received_data) < file_size:
                        chunk = client_socket.recv(1024)
                        if not chunk:
                            break
                        received_data += chunk
                    file.write(received_data)
                    print(f"File '{file_name}' downloaded successfully.")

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
