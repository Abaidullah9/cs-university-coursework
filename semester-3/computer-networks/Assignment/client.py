import socket

def start_ftp_client():
    # Create a TCP/IP socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Connect to the server at the specified address and port
    server_address = ('localhost', 65432)
    client_socket.connect(server_address)
    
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

if __name__ == '__main__':
    start_ftp_client()