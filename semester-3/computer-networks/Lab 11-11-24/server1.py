import socket
import threading
import json

class ChatServer:
    def __init__(self, host, port):
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.bind((host, port))
        self.server_socket.listen(100)
        self.clients = {}  
        self.groups = {}  
        self.users_file = "users.json" 
        self.load_users()  

    def load_users(self):
        try:
            with open(self.users_file, 'r') as f:
                self.registered_users = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.registered_users = {}  

    def save_users(self):
        with open(self.users_file, 'w') as f:
            json.dump(self.registered_users, f)

    def handle_signup(self, client_socket):
        client_socket.send("SIGNUP".encode())
        credentials = client_socket.recv(1024).decode().split()
        if len(credentials) != 2:
            client_socket.send("Sign-up failed. Please try again.".encode())
            return False

        username, password = credentials
        if username in self.registered_users:
            client_socket.send("Username already exists.".encode())
            return False

        self.registered_users[username] = password
        self.save_users()
        client_socket.send("Sign-up successful. You can now log in.".encode())
        return True

    def authenticate(self, client_socket):
        client_socket.send("LOGIN".encode())
        credentials = client_socket.recv(1024).decode().split()
        if len(credentials) != 2:
            client_socket.send("Invalid format. Authentication failed.".encode())
            return None

        username, password = credentials
        if username in self.registered_users and self.registered_users[username] == password:
            client_socket.send("Authentication successful.".encode())
            return username
        else:
            client_socket.send("Invalid credentials. Try again.".encode())
            return None

    def broadcast(self, message, sender=None):
        for client in self.clients:
            if client != sender:
                client.send(message.encode())

    def handle_client(self, client_socket, username):
        self.clients[client_socket] = username
        self.broadcast(f"{username} is now online")
        while True:
            try:
                message = client_socket.recv(1024).decode()
                if message == "DISCONNECT":
                    self.clients.pop(client_socket)
                    client_socket.send("DISCONNECT".encode())
                    client_socket.close()
                    self.broadcast(f"{username} has gone offline")
                    break
                elif message.startswith("GROUP"):
                    
                    pass
                elif message.startswith("MSG"):
                   
                    pass
                elif message.startswith("FILE"):
                    
                    pass
                else:
                    self.broadcast(f"{username}: {message}", sender=client_socket)
            except:
                client_socket.close()
                self.clients.pop(client_socket)
                self.broadcast(f"{username} has disconnected")
                break

    def accept_connections(self):
        print("Server is running and waiting for connections...")
        while True:
            client_socket, addr = self.server_socket.accept()
            client_socket.send("Do you want to SIGNUP or LOGIN?".encode())
            choice = client_socket.recv(1024).decode().upper()
            
            if choice == "SIGNUP":
                if self.handle_signup(client_socket):
                    choice = "LOGIN"
                else:
                    client_socket.close()
                    continue

            if choice == "LOGIN":
                while True:
                    username = self.authenticate(client_socket)
                    if username:
                        threading.Thread(target=self.handle_client, args=(client_socket, username)).start()
                        break
                    else:
                        client_socket.send("Retry login".encode())

server = ChatServer('127.0.0.1', 12345)
server.accept_connections()
