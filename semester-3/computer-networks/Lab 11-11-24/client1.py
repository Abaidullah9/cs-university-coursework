import socket
import threading

class ChatClient:
    def __init__(self, host, port):
        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.client_socket.connect((host, port))

    def sign_up(self):
        print("Signing up for a new account...")
        username = input("Choose a username: ")
        password = input("Choose a password: ")
        self.client_socket.send(f"{username} {password}".encode())
        response = self.client_socket.recv(1024).decode()
        print(response)
        return "successful" in response

    def login(self):
        while True:
            username = input("Username: ")
            password = input("Password: ")
            self.client_socket.send(f"{username} {password}".encode())
            response = self.client_socket.recv(1024).decode()
            print(response)
            if "successful" in response:
                return True
            elif "Retry login" in response:
                print("Incorrect credentials. Please try again.")
            else:
                return False

    def receive_messages(self):
        while True:
            try:
                message = self.client_socket.recv(1024).decode()
                print(message)
            except:
                print("Connection lost.")
                self.client_socket.close()
                break

    def start(self):
        choice = input("Do you want to SIGNUP or LOGIN? ").upper()
        self.client_socket.send(choice.encode())

        if choice == "SIGNUP":
            if not self.sign_up():
                print("Sign-up failed.")
                return
            choice = "LOGIN" 

        if choice == "LOGIN":
            if not self.login():
                print("Login failed.")
                return
            threading.Thread(target=self.receive_messages).start()

            while True:
                message = input("Enter message: ")
                if message == "DISCONNECT":
                    self.client_socket.send("DISCONNECT".encode())
                    break
                self.client_socket.send(message.encode())

client = ChatClient('127.0.0.1', 12345)
client.start()
