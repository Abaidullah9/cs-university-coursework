import socket

def client_connection():
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect(('localhost', 12345))
        print("Client Connected to Server Successfully.")
        client_socket.close()

    except socket.error as e:
        print(f"Socket Error: {e}")

if __name__ == "__main__":
    client_connection()