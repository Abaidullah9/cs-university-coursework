import socket
import os
from tqdm import tqdm  # Import tqdm for progress bar

# Constants for file size limit and upload directory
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

            if command.upper().startswith('DOWNLOAD'):
                filename = command[9:].strip()  # Extract filename from the command
                download_file(connection, filename, UPLOAD_DIRECTORY)

        except socket.error as e:
            print(f"Error during file reception: {e}")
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
            print("\n--- File Upload/Download Interface ---")
            command = input("Enter 'DOWNLOAD filename' to download a file or 'exit' to quit: ").strip().lower()
            if command == 'exit':
                print("Exiting...")
                break

            if command.startswith('download'):
                filename = command[9:].strip()  # Extract filename from the command
                if not filename:
                    print("Please specify a filename to download.")
                    continue
                
                # Send the DOWNLOAD command to the server
                client_socket.send(command.encode())
                file_size = client_socket.recv(1024).decode()

                if file_size.startswith('Error'):
                    print(file_size)
                    continue

                # Convert the file size to an integer
                file_size = int(file_size)

                # Open a new file to write the downloaded content
                with open(f"downloaded_{filename}", 'wb') as f:
                    bytes_received = 0
                    # Create a progress bar using tqdm
                    progress = tqdm(total=file_size, unit='B', unit_scale=True, desc=f"Downloading {filename}")

                    while bytes_received < file_size:
                        data = client_socket.recv(1024)
                        if not data:
                            break
                        f.write(data)
                        bytes_received += len(data)
                        progress.update(len(data))  # Update the progress bar
                    progress.close()
                    print(f"File '{filename}' downloaded successfully.")
            else:
                print("Invalid command. Please try again.")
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
