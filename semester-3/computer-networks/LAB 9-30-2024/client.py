import socket

# Create a TCP/IP socket for the client
Client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Define the server's address and port to connect to
Server_address = ('localhost', 64532)

# Connect the socket to the server
Client_socket.connect(Server_address)

try:
    # Send a message to the server
    message = input("Enter message to send to server: ")
    Client_socket.sendall(message.encode())

    # Wait to receive a response from the server
    data = Client_socket.recv(1024)
    print(f"Received from server: {data.decode()}")

finally:
    # Close the socket connection
    Client_socket.close()