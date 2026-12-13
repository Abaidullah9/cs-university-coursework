import socket
import os

def upload_file(server_host, server_port, file_path):
    try:
        print(f"Connecting to server at {server_host}:{server_port}...")
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((server_host, server_port))
        print("Connected successfully.")

        # Step 1: Send file size
        file_name = os.path.basename(file_path)
        file_size = os.path.getsize(file_path)
        print(f"Sending file size: {file_size}")
        client_socket.sendall(str(file_size).encode())

        # Wait for server acknowledgment
        response = client_socket.recv(1024).decode()
        print(f"Server acknowledgment for size: {response}")
        if "Error" in response:
            return

        # Step 2: Send file name
        print(f"Sending file name: {file_name}")
        client_socket.sendall(file_name.encode())

        # Wait for server acknowledgment
        response = client_socket.recv(1024).decode()
        print(f"Server acknowledgment for name: {response}")
        if "Error" in response:
            return

        # Step 3: Send file data
        print("Sending file data...")
        with open(file_path, "rb") as f:
            while chunk := f.read(1024):
                client_socket.sendall(chunk)

        # Receive final confirmation
        response = client_socket.recv(1024).decode()
        print(f"Server final response: {response}")

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        client_socket.close()
        print("Connection closed.")

# Run the client
file_to_upload = "Scenario.txt"
upload_file("127.0.0.1", 12346, file_to_upload)
