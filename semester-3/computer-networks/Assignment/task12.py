import asyncio
import socket
import os
import threading
import logging
from tqdm import tqdm  # Import tqdm for progress bar

# Constants for file size limit, upload directory, and file listing functionality
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB size limit
UPLOAD_DIRECTORY = 'uploaded_files'
SHARED_SECRET = 'securepassword'  # Shared password for authentication

# Set up logging
logging.basicConfig(filename='ftp_log.log', level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Function to generate unique filenames if the file already exists
def generate_unique_filename(upload_directory, filename):
    base, ext = os.path.splitext(filename)
    counter = 1
    new_filename = filename
    while os.path.exists(os.path.join(upload_directory, new_filename)):
        new_filename = f"{base}_{counter}{ext}"
        counter += 1
    return new_filename

# Function to list all files in the upload directory
def list_files(upload_directory):
    try:
        files = os.listdir(upload_directory)
        if files:
            return "\n".join(files)
        else:
            return "No files available."
    except Exception as e:
        logging.error(f"Error listing files: {e}")
        return f"Error listing files: {e}"

# Function to delete a file on the server
async def delete_file(connection, filename, upload_directory):
    try:
        file_path = os.path.join(upload_directory, filename)

        if not os.path.exists(file_path):
            await connection.send(b"Error: File not found.")
            return

        os.remove(file_path)
        await connection.send(b"File deleted successfully.")
        logging.info(f"File '{filename}' deleted successfully.")
    except Exception as e:
        logging.error(f"Error deleting file '{filename}': {e}")
        await connection.send(f"Error deleting file: {e}".encode())

# Function to rename a file on the server
async def rename_file(connection, old_name, new_name, upload_directory):
    try:
        old_file_path = os.path.join(upload_directory, old_name)
        new_file_path = os.path.join(upload_directory, new_name)

        if not os.path.exists(old_file_path):
            await connection.send(b"Error: Old file not found.")
            return

        if os.path.exists(new_file_path):
            await connection.send(b"Error: New file name already exists.")
            return

        os.rename(old_file_path, new_file_path)
        await connection.send(b"File renamed successfully.")
        logging.info(f"File '{old_name}' renamed to '{new_name}' successfully.")
    except Exception as e:
        logging.error(f"Error renaming file '{old_name}': {e}")
        await connection.send(f"Error renaming file: {e}".encode())

# Function to handle file download request on the server
async def download_file(connection, filename, upload_directory):
    try:
        file_path = os.path.join(upload_directory, filename)

        if not os.path.exists(file_path):
            await connection.send(b"Error: File not found.")
            return

        # Send the file size first
        file_size = os.path.getsize(file_path)
        await connection.send(str(file_size).encode())

        # Open the file in binary read mode
        with open(file_path, 'rb') as f:
            # Create a progress bar using tqdm
            progress = tqdm(total=file_size, unit='B', unit_scale=True, desc=f"Downloading {filename}")

            # Send the file in chunks
            chunk = f.read(1024)
            while chunk:
                await connection.send(chunk)
                progress.update(len(chunk))  # Update the progress bar
                chunk = f.read(1024)
            progress.close()
        logging.info(f"File '{filename}' sent to client.")
    except Exception as e:
        logging.error(f"Error while sending file '{filename}': {e}")
        await connection.send(f"Error while downloading file: {e}".encode())

# Function to authenticate the client using a shared secret (password)
async def authenticate_client(connection):
    try:
        await connection.send(b"Enter password: ")
        password = await connection.recv(1024)
        if password.decode() == SHARED_SECRET:
            await connection.send(b"Authentication successful.")
            logging.info(f"Client {connection.getpeername()} authenticated successfully.")
            return True
        else:
            await connection.send(b"Authentication failed.")
            logging.warning(f"Client {connection.getpeername()} failed authentication.")
            return False
    except Exception as e:
        logging.error(f"Error during authentication: {e}")
        await connection.send(b"Error during authentication.")
        return False

# Function to handle the client connection (multi-threaded)
async def handle_client(connection, client_address):
    logging.info(f"Connection from {client_address}")

    try:
        # Perform authentication before proceeding
        if not await authenticate_client(connection):
            await connection.close()
            return

        while True:
            command = await connection.recv(1024)
            command = command.decode()

            if command.upper().startswith('DOWNLOAD'):
                filename = command[9:].strip()  # Extract filename from the command
                await download_file(connection, filename, UPLOAD_DIRECTORY)
            elif command.upper().startswith('DELETE'):
                filename = command[7:].strip()  # Extract filename from the command
                await delete_file(connection, filename, UPLOAD_DIRECTORY)
            elif command.upper().startswith('RENAME'):
                parts = command[7:].split()
                if len(parts) == 2:
                    old_name, new_name = parts
                    await rename_file(connection, old_name, new_name, UPLOAD_DIRECTORY)
                else:
                    await connection.send(b"Error: Invalid RENAME command. Format: RENAME oldname newname.")
            else:
                await connection.send(b"Error: Invalid command.")

    except socket.error as e:
        logging.error(f"Error during file reception from {client_address}: {e}")
    except Exception as e:
        logging.error(f"Unexpected error occurred while handling client {client_address}: {e}")
    finally:
        await connection.close()
        logging.info(f"Connection with {client_address} closed.")

# FTP Server with multiple client support and authentication
async def start_ftp_server():
    try:
        # Create a TCP/IP socket
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_address = ('localhost', 65432)
        server_socket.bind(server_address)
        server_socket.listen(5)
        logging.info("Server listening on port 65432...")

        # Ensure the upload directory exists
        if not os.path.exists(UPLOAD_DIRECTORY):
            os.makedirs(UPLOAD_DIRECTORY)

        while True:
            # Accept a connection from the client
            connection, client_address = server_socket.accept()

            # Start a new thread to handle the client
            client_thread = threading.Thread(target=asyncio.run, args=(handle_client(connection, client_address),))
            client_thread.start()

    except Exception as e:
        logging.error(f"Error starting FTP server: {e}")

# FTP Client with asynchronous communication
async def start_ftp_client():
    try:
        # Create a TCP/IP socket
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_address = ('localhost', 65432)

        client_socket.connect(server_address)
        logging.info(f"Connected to server at {server_address}")

        # Perform authentication by sending the password
        password = input("Enter password for authentication: ")
        await client_socket.send(password.encode())
        response = await client_socket.recv(1024)
        print(response.decode())

        if response.decode() == "Authentication successful.":
            while True:
                print("\n--- File Management Interface ---")
                command = input("Enter command (DOWNLOAD, DELETE, RENAME, or exit): ").strip().lower()
                if command == 'exit':
                    print("Exiting...")
                    break

                if command.startswith('download'):
                    filename = command[9:].strip()  # Extract filename from the command
                    if not filename:
                        print("Please specify a filename to download.")
                        continue

                    # Send the DOWNLOAD command to the server
                    await client_socket.send(command.encode())
                    file_size = await client_socket.recv(1024)

                    if file_size.startswith(b'Error'):
                        print(file_size.decode())
                        continue

                    # Convert the file size to an integer
                    file_size = int(file_size.decode())

                    # Open a new file to write the downloaded content
                    with open(f"downloaded_{filename}", 'wb') as f:
                        bytes_received = 0
                        # Create a progress bar using tqdm
                        progress = tqdm(total=file_size, unit='B', unit_scale=True, desc=f"Downloading {filename}")

                        while bytes_received < file_size:
                            data = await client_socket.recv(1024)
                            if not data:
                                break
                            f.write(data)
                            bytes_received += len(data)
                            progress.update(len(data))  # Update the progress bar
                        progress.close()
                        logging.info(f"File '{filename}' downloaded successfully.")
                        print(f"File '{filename}' downloaded successfully.")
                
                elif command.startswith('delete'):
                    filename = command[7:].strip()
                    if not filename:
                        print("Please specify a filename to delete.")
                        continue

                    # Send the DELETE command to the server
                    await client_socket.send(command.encode())
                    response = await client_socket.recv(1024)
                    print(response.decode())
                
                elif command.startswith('rename'):
                    parts = command[7:].split()
                    if len(parts) != 2:
                        print("Please provide both old and new filenames.")
                        continue

                    old_name, new_name = parts
                    # Send the RENAME command to the server
                    await client_socket.send(command.encode())
                    response = await client_socket.recv(1024)
                    print(response.decode())
                else:
                    print("Invalid command. Please try again.")
        else:
            print("Authentication failed. Connection closing.")
            logging.warning("Authentication failed. Closing connection.")
            await client_socket.close()

    except socket.error as e:
        logging.error(f"Connection error: {e}")
    except Exception as e:
        logging.error(f"Unexpected error occurred in client: {e}")
    finally:
        await client_socket.close()
        logging.info("Client connection closed.")

# Main entry point to select client or server
if __name__ == '__main__':
    role = input("Start as (client/server)? ").strip().lower()
    if role == 'client':
        asyncio.run(start_ftp_client())
    elif role == 'server':
        asyncio.run(start_ftp_server())
    else:
        logging.error("Invalid choice. Please enter 'client' or 'server'.")
        print("Invalid choice. Please enter 'client' or 'server'.")
