import socket
import os
import logging
import threading

# Set up logging
logging.basicConfig(filename='ftp_log.log', level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Constants
UPLOAD_DIRECTORY = 'uploaded_files'
SHARED_SECRET = 'securepassword'

# Function to authenticate the client using a shared secret (password)
def authenticate_client(connection):
    try:
        connection.send(b"Enter password: ")
        password = connection.recv(1024).decode()
        if password == SHARED_SECRET:
            connection.send(b"Authentication successful.")
            logging.info(f"Client {connection.getpeername()} authenticated successfully.")
            return True
        else:
            connection.send(b"Authentication failed.")
            logging.warning(f"Client {connection.getpeername()} failed authentication.")
            return False
    except Exception as e:
        logging.error(f"Error during authentication: {e}")
        connection.send(b"Error during authentication.")
        return False

# Function to handle the client connection (multi-threaded)
def handle_client(connection, client_address):
    logging.info(f"Connection from {client_address}")

    try:
        # Perform authentication before proceeding
        if not authenticate_client(connection):
            connection.close()
            return

        while True:
            command = connection.recv(1024).decode()

            if command.upper().startswith('DOWNLOAD'):
                filename = command[9:].strip()  # Extract filename from the command
                download_file(connection, filename)

    except socket.error as e:
        logging.error(f"Error during file reception from {client_address}: {e}")
    except Exception as e:
        logging.error(f"Unexpected error occurred while handling client {client_address}: {e}")
    finally:
        connection.close()
        logging.info(f"Connection with {client_address} closed.")

# Function to handle file download request on the server
def download_file(connection, filename):
    try:
        file_path = os.path.join(UPLOAD_DIRECTORY, filename)

        if not os.path.exists(file_path):
            connection.send(b"Error: File not found.")
            return

        # Send the file size first
        file_size = os.path.getsize(file_path)
        connection.send(str(file_size).encode())

        # Open the file in binary read mode
        with open(file_path, 'rb') as f:
            chunk = f.read(1024)
            while chunk:
                connection.send(chunk)
                chunk = f.read(1024)
        logging.info(f"File '{filename}' sent to client.")
    except Exception as e:
        logging.error(f"Error while sending file '{filename}': {e}")
        connection.send(f"Error while downloading file: {e}".encode())

# FTP Server with multiple client support and authentication
def start_ftp_server():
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
            client_thread = threading.Thread(target=handle_client, args=(connection, client_address))
            client_thread.start()

    except Exception as e:
        logging.error(f"Error starting FTP server: {e}")

# FTP Client with authentication
def start_ftp_client():
    try:
        # Create a TCP/IP socket
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_address = ('localhost', 65432)

        client_socket.connect(server_address)
        logging.info(f"Connected to server at {server_address}")

        # Perform authentication by sending the password
        password = input("Enter password for authentication: ")
        client_socket.send(password.encode())
        response = client_socket.recv(1024).decode()
        print(response)

        if response == "Authentication successful.":
            while True:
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

                    file_size = int(file_size)
                    with open(f"downloaded_{filename}", 'wb') as f:
                        bytes_received = 0
                        while bytes_received < file_size:
                            data = client_socket.recv(1024)
                            if not data:
                                break
                            f.write(data)
                            bytes_received += len(data)
                    logging.info(f"File '{filename}' downloaded successfully.")
                    print(f"File '{filename}' downloaded successfully.")
        else:
            print("Authentication failed. Connection closing.")
            logging.warning("Authentication failed. Closing connection.")
            client_socket.close()

    except socket.error as e:
        logging.error(f"Connection error: {e}")
    except Exception as e:
        logging.error(f"Unexpected error occurred in client: {e}")
    finally:
        client_socket.close()
        logging.info("Client connection closed.")

# Main entry point to select client or server
if __name__ == '__main__':
    role = input("Start as (client/server)? ").strip().lower()
    if role == 'client':
        start_ftp_client()
    elif role == 'server':
        start_ftp_server()
    else:
        logging.error("Invalid choice. Please enter 'client' or 'server'.")
        print("Invalid choice. Please enter 'client' or 'server'.")
