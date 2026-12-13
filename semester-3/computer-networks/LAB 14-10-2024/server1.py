import socket
import threading

clients = []  
client_usernames = {} 

def broadcast(message, sender_socket=None, system_message=False):
    for client in clients:
        if client != sender_socket:
            try:
                if system_message:
                    client.sendall(f"{message}".encode())
                else:
                    client.sendall(message)
            except Exception as e:
                print(f"Error sending message to client: {e}")
                clients.remove(client)  


def handle_client(client_socket, client_address):
    print(f"Connected to {client_address}")
    try:
      
        username = client_socket.recv(1024).decode()
        client_usernames[client_socket] = username
        clients.append(client_socket)
        
        
        welcome_message = f"{username} has joined the chat!"
        print(welcome_message)
        broadcast(welcome_message, system_message=True)

        while True:
            data = client_socket.recv(1024)
            if not data:
                break
            message = f"{username}: {data.decode()}"
            print(message)
            broadcast(message.encode(), client_socket)  
    except (ConnectionResetError, BrokenPipeError):
        print(f"Connection lost with {client_address}")
    finally:
        clients.remove(client_socket)
        farewell_message = f"{username} has left the chat."
        print(farewell_message)
        broadcast(farewell_message, system_message=True)
        client_socket.close()


def get_local_ip():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect(('8.8.8.8', 80)) 
            ip = s.getsockname()[0]  
        except Exception:
            ip = '127.0.0.1'
    return ip

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  
    host_ip = get_local_ip()  
    server_address = (host_ip, 65431)  
    server_socket.bind(server_address) 
    server_socket.listen(5)
    print(f"Server is running on {host_ip}:{65431}, waiting for connections...")

    try:
        while True:
            client_socket, client_address = server_socket.accept() 
            client_thread = threading.Thread(target=handle_client, args=(client_socket, client_address)) 
            client_thread.start() 
    except KeyboardInterrupt:
        print("\nServer is shutting down.")
        broadcast("Server is shutting down.", system_message=True) 
        server_socket.close()

start_server()
