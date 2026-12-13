import socket
import os
import threading
import logging

MAX_FILE_SIZE = 10 * 1024 * 1024
SECRET_PASSWORD = "securepassword"
LOG_FILE = "server_log.log"

logging.basicConfig(filename=LOG_FILE, level=logging.DEBUG, 
                    format='%(asctime)s - %(levelname)s - %(message)s')

def handle_client_connection(client_socket):
    try:
        password = client_socket.recv(1024).decode()

        if password != SECRET_PASSWORD:
            client_socket.sendall(b"Error: Incorrect password.")
            logging.warning("Client authentication failed.")
            client_socket.close()
            return
        
        logging.info("Client authenticated successfully.")

        command = client_socket.recv(1024).decode()

        if command.startswith('DOWNLOAD'):
            file_name = command.split(' ')[1]
            
            if not os.path.exists(file_name):
                client_socket.sendall(b"Error: File not found.")
                logging.warning(f"File '{file_name}' not found.")
                return

            file_size = os.path.getsize(file_name)
            client_socket.sendall(str(file_size).encode())

            with open(file_name, 'rb') as file:
                total_sent = 0
                while (chunk := file.read(1024)):
                    client_socket.sendall(chunk)
                    total_sent += len(chunk)
                    progress = (total_sent / file_size) * 100
                    logging.info(f"Progress: {progress:.2f}% for file '{file_name}'")

            logging.info(f"File '{file_name}' sent successfully.")
        else:
            client_socket.sendall(b"Invalid command.")
            logging.warning(f"Invalid command received: {command}")

    except FileNotFoundError as e:
        client_socket.sendall(b"Error: File not found.")
        logging.error(f"File not found error: {e}")
    except ConnectionError as e:
        logging.error(f"Connection error: {e}")
    except TimeoutError as e:
        logging.error(f"Timeout error: {e}")
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
    finally:
        client_socket.close()

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        server_socket.bind(('localhost', 12345))
        server_socket.listen(5)
        logging.info("Server listening on port 12345...")
    except socket.error as e:
        logging.error(f"Socket error: {e}")
        return

    while True:
        try:
            client_socket, addr = server_socket.accept()
            logging.info(f"Connection established with {addr}")
            client_thread = threading.Thread(target=handle_client_connection, args=(client_socket,))
            client_thread.start()
        except Exception as e:
            logging.error(f"Error while accepting client connection: {e}")

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client_socket.connect(('localhost', 12345))
    except ConnectionError as e:
        logging.error(f"Connection error: {e}")
        return

    password = input("Enter password to authenticate: ")
    client_socket.sendall(password.encode())

    auth_response = client_socket.recv(1024).decode()
    if auth_response != "Error: Incorrect password.":
        logging.info("Authenticated successfully.")
    else:
        logging.warning("Authentication failed.")
        client_socket.close()
        return

    file_to_download = input("Enter the filename to download: ")
    client_socket.sendall(f"DOWNLOAD {file_to_download}".encode())

    try:
        file_size = int(client_socket.recv(1024).decode())
        if file_size == 0:
            logging.warning("Error: File not found.")
            client_socket.close()
            return

        with open(f"downloaded_{file_to_download}", "wb") as file:
            total_received = 0
            while total_received < file_size:
                chunk = client_socket.recv(1024)
                file.write(chunk)
                total_received += len(chunk)
                progress = (total_received / file_size) * 100
                logging.info(f"Download Progress: {progress:.2f}%")

        logging.info(f"File '{file_to_download}' downloaded successfully.")
    except Exception as e:
        logging.error(f"Error during file download: {e}")
    finally:
        client_socket.close()

if __name__ == "__main__":
    choice = input("Run as Server (s) or Client (c): ").lower()
    if choice == 's':
        start_server()
    elif choice == 'c':
        start_client()
