import socket
import os

# Constants
UPLOAD_DIRECTORY = "uploads/"
MAX_FILE_SIZE = 1 * 1024 * 1024  # 1 MB limit

# Ensure the upload directory exists
if not os.path.exists(UPLOAD_DIRECTORY):
    os.makedirs(UPLOAD_DIRECTORY)

def save_file_with_unique_name(directory, file_name, file_data):
    """
    Save the uploaded file with a unique name to avoid overwriting existing files.
    """
    base_name, ext = os.path.splitext(file_name)
    counter = 1
    unique_name = file_name

    # Check for duplicates and append a counter to the file name if necessary
    while os.path.exists(os.path.join(directory, unique_name)):
        unique_name = f"{base_name}_{counter}{ext}"
        counter += 1

    # Write the file data to the disk
    with open(os.path.join(directory, unique_name), "wb") as file:
        file.write(file_data)

    print(f"File saved as {unique_name}")
    return unique_name

def start_server():
    """
    Start the file upload server.
    """
    host = '127.0.0.1'
    port = 12346
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(5)  # Allow up to 5 queued connections
    print(f"Server started. Listening on {host}:{port}")

    while True:
        conn, addr = server_socket.accept()  # Wait for a client connection
        print(f"Connection established with {addr}")

        try:
            # Step 1: Receive file size
            file_size_data = conn.recv(1024).decode()
            print(f"Received file size: {file_size_data}")
            if not file_size_data:
                print("No file size received. Closing connection.")
                conn.close()
                continue

            file_size = int(file_size_data)
            if file_size > MAX_FILE_SIZE:
                conn.sendall(b"Error: File size exceeds the limit.")
                print(f"Rejected file from {addr}: size {file_size} exceeds limit.")
                conn.close()
                continue

            conn.sendall(b"Size received")  # Acknowledge file size

            # Step 2: Receive file name
            file_name = conn.recv(1024).decode()
            print(f"Received file name: {file_name}")
            if not file_name:
                print("No file name received. Closing connection.")
                conn.close()
                continue

            conn.sendall(b"Name received")  # Acknowledge file name

            # Step 3: Receive file data
            print(f"Receiving file data ({file_size} bytes)...")
            received_data = b""
            while len(received_data) < file_size:
                chunk = conn.recv(1024)
                if not chunk:
                    break
                received_data += chunk

            print(f"Received {len(received_data)} bytes of file data.")

            # Save the file
            saved_name = save_file_with_unique_name(UPLOAD_DIRECTORY, file_name, received_data)
            conn.sendall(f"File '{saved_name}' uploaded successfully.".encode())

        except Exception as e:
            print(f"An error occurred: {e}")
            conn.sendall(b"Error: An unexpected error occurred.")
        finally:
            conn.close()  # Close the connection after handling

# Run the server
if __name__ == "__main__":
    start_server()