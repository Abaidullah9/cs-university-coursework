import socket
import os
import threading

# Constants for server address and port
SERVER_ADDRESS = ('localhost', 65432)

# Function for the FTP client
def start_ftp_client():
    # Create a TCP/IP socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Connect to the server at the specified address and port
    client_socket.connect(SERVER_ADDRESS)

    try:
        while True:
            # Prompt user to enter the filename to upload
            filename = input("Enter the name of the file to upload (or 'exit' to quit): ")
            if filename.lower() == 'exit':  # Check if the user wants to exit
                break

            try:
                # Open the file in read-binary mode
                with open(filename, 'rb') as f:
                    client_socket.send(filename.encode())  # Send the filename first

                    # Send the file content in chunks
                    bytes_read = f.read(1024)
                    while bytes_read:
                        client_socket.send(bytes_read)  # Send each chunk of data
                        bytes_read = f.read(1024)  # Read the next chunk
                    print(f"Uploaded {filename} to the server.")
            except FileNotFoundError:
                # Handle the case where the file is not found
                print(f"File {filename} not found. Please try again.")
    finally:
        # Close the client connection
        client_socket.close()
        print("Client connection closed.")

# Function to handle client connections on the server
def handle_client(connection, client_address, upload_directory):
    try:
        print(f"Connection from {client_address}")
        
        # Receive the filename from the client
        filename = connection.recv(1024).decode()
        
        # Create the full path to save the uploaded file
        file_path = os.path.join(upload_directory, filename)
        print(f"Receiving file: {filename}")
        
        # Open the file in write-binary mode
        with open(file_path, 'wb') as f:
            # Receive the file data from the client
            bytes_received = connection.recv(1024)
            while bytes_received:
                f.write(bytes_received)  # Write the received data to the file
                bytes_received = connection.recv(1024)  # Receive more data
        
        print(f"File {filename} uploaded successfully to {upload_directory}.")
    
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        # Close the connection
        connection.close()
        print(f"Connection closed with {client_address}")

# Function for the FTP server
def start_ftp_server(upload_directory):
    try:
        # Ensure the upload directory exists; create it if it doesn't
        if not os.path.exists(upload_directory):
            os.makedirs(upload_directory)
        
        # Create a TCP/IP socket
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Bind the socket to the address and port
        server_socket.bind(SERVER_ADDRESS)
        
        # Listen for incoming connections
        server_socket.listen(1)
        print("FTP server is listening on port 65432...")
    except Exception as e:
        print(f"An error occurred: {e}")
    
    while True:
        # Accept a connection from the client
        connection, client_address = server_socket.accept()
        
        # Handle the client in a new thread
        client_thread = threading.Thread(target=handle_client, args=(connection, client_address, upload_directory))
        client_thread.start()

# Main entry point to select client or server mode
if __name__ == '__main__':
    role = input("Start as (client/server)? ").strip().lower()
    if role == 'client':
        start_ftp_client()
    elif role == 'server':
        upload_directory = 'uploaded_files'  # Specify the directory to save uploaded files
        start_ftp_server(upload_directory)  # Start the FTP server
    else:
        print("Invalid choice. Please enter 'client' or 'server'.")
