import socket

# Create a TCP/IP socket using IPv4 (AF_INET) and TCP protocol (SOCK_STREAM)
Server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Define the server address (localhost/loopback) and port (64532)
Server_address = ('127.0.0.1', 64532)

# Bind the socket to the server address and port
Server_socket.bind(Server_address)

# Start listening for incoming connections, with a backlog of 1 (meaning it can handle 1 queued connection)
Server_socket.listen(1)
print("Server Is Listening....")

# Infinite loop to continuously accept and handle incoming connections
while True:
    # Accept a new connection from a client. This call blocks until a connection is made.
    Connection, Client_Address = Server_socket.accept()

    try:
        # Print the client's address (IP and port) when connected
        print(f"Connected to {Client_Address}")

        # Start another loop to receive data from the connected client
        while True:
            # Receive up to 1024 bytes of data from the client
            data = Connection.recv(1024)

            # If data is received, process it
            if data:
                # Print the data received from the client
                print(f"Received: {data.decode()}")

                # Send a response back to the client acknowledging receipt of the data
                Connection.sendall(b"Server Received " + data)
            else:
                # If no data is received, the client has closed the connection
                print("Connection Closed By", Client_Address)
                break  # Exit the inner loop and close the connection
    finally:
        # Always close the connection when finished, even if an error occurs
        Connection.close()
