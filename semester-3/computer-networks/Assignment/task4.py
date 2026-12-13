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
            print(f"\nSuccessfully connected to the server at {server_address}. Ready to upload files.")
        except ConnectionRefusedError:
            print("Error: Unable to connect to the server. Please ensure the server is running.")
            return
        
        try:
            while True:
                # Improved user interface with clear prompts
                print("\n--- File Upload Interface ---")
                filename = input("Enter the full path of the file to upload (or type 'exit' to quit): ").strip()
                
                # Exit the program if the user types 'exit'
                if filename.lower() == 'exit':  
                    print("Exiting the program. Goodbye!")
                    break
                
                # Check if the file exists
                if not os.path.isfile(filename):
                    print(f"Error: The file '{filename}' was not found. Please try again with a valid file path.")
                    continue

                try:
                    # Open the file in read-binary mode
                    with open(filename, 'rb') as f:
                        # Send the filename to the server
                        client_socket.send(filename.encode())  
                        
                        # Send the file content in chunks
                        print(f"\nUploading '{filename}' to the server...")
                        bytes_read = f.read(1024)
                        while bytes_read:
                            client_socket.send(bytes_read)  # Send each chunk of data
                            bytes_read = f.read(1024)  # Read the next chunk
                        
                        print(f"Successfully uploaded '{filename}' to the server.")
                except socket.error as e:
                    print(f"Error during file upload: {e}")
        finally:
            # Close the client connection
            client_socket.close()
            print("\nClient connection closed. Goodbye!")
    except socket.error as e:
        print(f"Client error: {e}")

if __name__ == '__main__':
     start_ftp_client()
 