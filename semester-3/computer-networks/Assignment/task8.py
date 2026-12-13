import socket
import os
import threading
from tqdm import tqdm  # Import tqdm for progress bar

# Constants for upload directory
UPLOAD_DIRECTORY = 'uploaded_files'

# Function to handle file download request on the server
def download_file(connection, filename, upload_directory):
    file_path = os.path.join(upload_directory, filename)

    if not os.path.exists(file_path):
        connection.send(b"Error: File not found.")
        return

    try:
        # Send the file size first
        file_size = os.path.getsize(file_path)
        connection.send(str(file_size).encode())

        # Open the file in binary read mode
        with open(file_path, 'rb') as f:
            # Create a progress bar using tqdm
            progress = tqdm(total=file_size, unit='B', unit_scale=True, desc=f"Downloading {filename}")

            # Send the file in chunks
            chunk = f.read(1024)
            while chunk:
                connection.send(chunk)
                progress.update(len(chunk))  # Update the progress bar
                chunk = f.read(1024)
            progress.close()
        print(f"File '{filename}' sent to client.")
    except Exception as e:
        connection.send(f"Error while downloading file: {e}".encode())

# Function to handle the client connection (multi-threaded)
def handle_client(connection, client_address):
    print(f"Connection from {client_address}")

    try:
        while True:
            command = connection.recv(1024).decode()

            if command.upper().startswith('DOWNLOAD'):
                filename = command[9:].strip()  # Extract filename from the command
                download_file(connection, filename, UPLOAD_DIRECTORY)

    except socket.error as e:
        print(f"Error during file reception from {client_address}: {e}")
    finally:
        connection.close()
        print(f"Connection with {client_address} closed.")

# FTP Server with multiple client support
def start_ftp_server():
    # Create a TCP/IP socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_address = ('localhost', 65432)
    server_socket.bind(server_address)
    server_socket.listen(5)
    print("Server listening on port 65432...")

    # Ensure the upload directory exists
    if not os.path.exists(UPLOAD_DIRECTORY):
        os.makedirs(UPLOAD_DIRECTORY)

    while True:
        # Accept a connection from the client
        connection, client_address = server_socket.accept()
        
        # Start a new thread to handle the client
        client_thread = threading.Thread(target=handle_client, args=(connection, client_address))
        client_thread.start()

# Main entry point to select client or server
if __name__ == '__main__':
    role = input("Start as (client/server)? ").strip().lower()
    if role == 'server':
        start_ftp_server()
    else:
        print("Invalid choice. Please enter 'server'.")
