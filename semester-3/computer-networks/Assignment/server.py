import socket
import os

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
    except Exception as e:
        print(f"An error occurred: {e}")
    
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
        
        finally:
            # Close the connection
            connection.close()
            print(f"Connection closed with {client_address}")

if __name__ == '__main__':
    upload_directory = 'uploaded_files'  # Specify the directory to save uploaded files
    start_ftp_server(upload_directory)  # Start the FTP server
