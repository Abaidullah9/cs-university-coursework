import socket
import os

# Constants for file listing functionality
UPLOAD_DIRECTORY = 'uploaded_files'

# Function to list all files in the upload directory
def list_files(upload_directory):
    try:
        files = os.listdir(upload_directory)
        if files:
            return "\n".join(files)
        else:
            return "No files available."
    except Exception as e:
        return f"Error while listing files: {e}"

# FTP Server
def start_ftp_server():
    # Create a TCP/IP socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_address = ('localhost', 65432)
    server_socket.bind(server_address)
    server_socket.listen(1)
    print("Server listening on port 65432...")

    # Ensure the upload directory exists
    if not os.path.exists(UPLOAD_DIRECTORY):
        os.makedirs(UPLOAD_DIRECTORY)

    while True:
        # Accept a connection from the client
        connection, client_address = server_socket.accept()
        try:
            print(f"Connection from {client_address}")
            # Receive the command from the client
            command = connection.recv(1024).decode()

            if command.upper() == 'LIST':
                # Send the list of files in the upload directory
                file_list = list_files(UPLOAD_DIRECTORY)
                connection.send(file_list.encode())
                print("Sent file list to client.")
        except socket.error as e:
            print(f"Error during command reception: {e}")
        finally:
            connection.close()

# FTP Client
def start_ftp_client():
    # Create a TCP/IP socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_address = ('localhost', 65432)

    try:
        client_socket.connect(server_address)
        print(f"Connected to server at {server_address}")

        while True:
            print("\n--- File Upload Interface ---")
            command = input("Enter 'LIST' to list files or 'exit' to quit: ").strip().lower()
            if command == 'exit':
                print("Exiting...")
                break

            if command == 'list':
                # Send the LIST command to the server
                client_socket.send(b'LIST')
                file_list = client_socket.recv(1024).decode()
                print("\nFiles on server:")
                print(file_list)

    except socket.error as e:
        print(f"Connection error: {e}")
    finally:
        client_socket.close()
        print("Client connection closed.")

# Main entry point to select client or server
if __name__ == '__main__':
    role = input("Start as (client/server)? ").strip().lower()
    if role == 'client':
        start_ftp_client()
    elif role == 'server':
        start_ftp_server()
    else:
        print("Invalid choice. Please enter 'client' or 'server'.")
