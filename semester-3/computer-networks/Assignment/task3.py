import socket
import os

def generate_unique_filename(upload_directory, filename):
    """
    Generate a unique filename by appending a counter to avoid duplicates.
    """
    base_filename, extension = os.path.splitext(filename)
    counter = 1
    new_filename = filename
    while os.path.exists(os.path.join(upload_directory, new_filename)):
        new_filename = f"{base_filename}_{counter}{extension}"
        counter += 1
    return new_filename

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
                
                # Check if the file already exists in the upload directory
                file_path = os.path.join(upload_directory, filename)
                
                if os.path.exists(file_path):
                    # If file exists, generate a unique filename
                    print(f"File {filename} already exists. Generating a unique filename.")
                    filename = generate_unique_filename(upload_directory, filename)
                    file_path = os.path.join(upload_directory, filename)
                
                print(f"Receiving file: {filename}")
                
                # Receive the file data in chunks and save it to the file
                data_received = b''  # Start with an empty byte string
                
                while True:
                    chunk = connection.recv(1024)
                    if not chunk:
                        break
                    if b"END_OF_FILE" in chunk:
                        chunk = chunk.replace(b"END_OF_FILE", b"")
                        data_received += chunk
                        break
                    data_received += chunk
                
                # Save the file after receiving the data
                with open(file_path, 'wb') as f:
                    f.write(data_received)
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
    upload_directory = 'uploaded_files'  # Specify the directory to save uploaded files
    start_ftp_server(upload_directory)  # Start the FTP server
