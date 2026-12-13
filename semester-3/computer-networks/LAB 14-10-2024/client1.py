import socket
import threading

def receive_messages(client_socket):
    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                break
            print(data.decode())
        except:
            print("Connection closed by the server.")
            break

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 
    server_address = ('10.75.7.178', 65431) 

    try:
        client_socket.connect(server_address)  
        print(f"Connected to server at {server_address[0]}:{server_address[1]}")

        
        username = input("Enter your username: ")
        client_socket.sendall(username.encode())  

        receive_thread = threading.Thread(target=receive_messages, args=(client_socket,))
        receive_thread.start()

        print("Type 'exit' to leave the chat.")
        while True:
            message = input(f"{username}: ")  
            if message.strip().lower() == 'exit':
                print("Closing connection...")
                break
            if message.strip():
                client_socket.sendall(message.encode()) 
            else:
                print("Empty message, please type something.")
    except ConnectionRefusedError:
        print("Failed to connect to the server. Is the server running?")
    finally:
        client_socket.close() 

if __name__ == "__main__":
    start_client() 
