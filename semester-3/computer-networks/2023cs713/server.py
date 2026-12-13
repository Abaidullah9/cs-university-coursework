import socket
import threading
import os
import json

clients = []  
client_usernames = {} 
groups = {}  
users_file = "users.json"  

def load_users():
    try:
        with open(users_file, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

registered_users = load_users()

def save_users():
    with open(users_file, 'w') as f:
        json.dump(registered_users, f)

def broadcast(message, sender_socket=None, system_message=False):
    for client in clients:
        if client != sender_socket:
            try:
                client.sendall(f"{message}".encode() if system_message else message)
            except Exception as e:
                print(f"Error sending message to client: {e}")
                clients.remove(client)  

def handle_client(client_socket, client_address):
    print(f"Connected to {client_address}")
    try:
        client_socket.sendall("LOGIN_OR_SIGNUP".encode())
        choice = client_socket.recv(1024).decode()

        if choice == "SIGNUP":
            username, password = client_socket.recv(1024).decode().split()
            if username in registered_users:
                client_socket.sendall("USER_EXISTS".encode())
                return
            registered_users[username] = password
            save_users()
            client_socket.sendall("SIGNUP_SUCCESS".encode())

        elif choice == "LOGIN":
            username, password = client_socket.recv(1024).decode().split()
            if registered_users.get(username) == password:
                client_socket.sendall("LOGIN_SUCCESS".encode())
                client_usernames[client_socket] = username
                clients.append(client_socket)
            else:
                client_socket.sendall("LOGIN_FAIL".encode())
                return

        broadcast(f"{username} has joined the chat!", system_message=True)
        print(f"{username} has joined the chat!")

        while True:
            data = client_socket.recv(1024)
            if not data:
                break
            
            command = data.decode()
            
            if command.startswith("MSG"):
                message = command[4:]
                broadcast(f"{username}: {message}", client_socket)
                
            elif command.startswith("FILE"):
                filename = command.split()[1]
                file_size = int(command.split()[2])
                if file_size > 1024 * 1024: 
                    client_socket.sendall("FILE_TOO_LARGE".encode())
                    continue
                with open(filename, 'wb') as f:
                    bytes_received = 0
                    while bytes_received < file_size:
                        chunk = client_socket.recv(1024)
                        bytes_received += len(chunk)
                        f.write(chunk)
                broadcast(f"{username} has uploaded {filename}.", system_message=True)

            elif command.startswith("GROUP"):
                action, group_name = command.split()[1:3]
                if action == "CREATE":
                    groups[group_name] = [client_socket]
                    client_socket.sendall(f"Group '{group_name}' created.".encode())
                elif action == "JOIN":
                    if group_name in groups:
                        groups[group_name].append(client_socket)
                        client_socket.sendall(f"Joined group '{group_name}'.".encode())
                    else:
                        client_socket.sendall(f"Group '{group_name}' does not exist.".encode())
                elif action == "LEAVE":
                    if group_name in groups and client_socket in groups[group_name]:
                        groups[group_name].remove(client_socket)
                        client_socket.sendall(f"Left group '{group_name}'.".encode())

            elif command.startswith("DISCONNECT"):
                break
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
