import socket
import os

def start_ftp_client():
    try:
        # Create a TCP/IP socket
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # Connect to the server at the specified address and port
        server_address = ('localhost', 65432)
        try:
            client_socket.connect(server_address)
        except ConnectionRefusedError:
            print("Error: Unable to connect to the server. Please ensure the server is running.")
            return
        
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
                except socket.error as e:
                    print(f"Error during file upload: {e}")
        finally:
            # Close the client connection
            client_socket.close()
            print("Client connection closed.")
    except socket.error as e:
        print(f"Client error: {e}")

def start_ftp_server(upload_directory):
    try:
        # Ensure the upload directory exists; create it if it doesn't
        if not os.path.exists(upload_directory):
            os.makedirs(upload_directory)
        
        # Create a TCP/IP socket
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Bind the socket to the address and port
        server_address = ('localhost', 65432)
        server_socket.bind(server_address)
        
        # Listen for incoming connections
        server_socket.listen(1)
        print("FTP server is listening on port 65432...")
        
        while True:
            # Accept a connection from a client
            connection, client_address = server_socket.accept()
            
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
            except socket.error as e:
                print(f"Error during file reception: {e}")
            finally:
                # Close the connection
                connection.close()
                print(f"Connection closed with {client_address}")
    except socket.error as e:
        print(f"Server error: {e}")
    except Exception as e:
        print(f"Unexpected server error: {e}")

if __name__ == '__main__':
    role = input("Start as (client/server)? ").strip().lower()
    if role == 'client':
        start_ftp_client()
    elif role == 'server':
        upload_directory = 'uploaded_files'  # Specify the directory to save uploaded files
        start_ftp_server(upload_directory)  # Start the FTP server
    else:
        print("Invalid choice. Please enter 'client' or 'server'.")
