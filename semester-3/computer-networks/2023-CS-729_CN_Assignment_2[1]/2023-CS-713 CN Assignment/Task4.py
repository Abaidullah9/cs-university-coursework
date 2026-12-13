import socket
import os

SERVER_ADDRESS = 'localhost'
SERVER_PORT = 12345

def send_file(file_path):
    try:
        if not os.path.exists(file_path):
            print(f"Error: File '{file_path}' does not exist. Please check the path and try again.")
            return

        file_size = os.path.getsize(file_path)
        print(f"Preparing to send file: {file_path} (Size: {file_size} bytes)")

        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((SERVER_ADDRESS, SERVER_PORT))

        client_socket.sendall(str(file_size).encode())
        file_name = os.path.basename(file_path)
        client_socket.sendall(file_name.encode())

        server_response = client_socket.recv(1024).decode()
        if server_response == "Error: File size exceeds the limit.":
            print(server_response)
            client_socket.close()
            return

        with open(file_path, "rb") as file:
            while chunk := file.read(1024):
                client_socket.sendall(chunk)

        print(f"File '{file_name}' uploaded successfully.")
        client_socket.close()

    except Exception as e:
        print(f"Error occurred: {e}")

if __name__ == "__main__":
    file_to_send = input("Enter the path of the file you want to upload: ")
    send_file(file_to_send)
