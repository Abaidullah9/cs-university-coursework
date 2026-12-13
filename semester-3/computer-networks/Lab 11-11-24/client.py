import socket
import threading
import os

def get_local_ip():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect(('8.8.8.8', 80))
            ip = s.getsockname()[0]
        except Exception:
            ip = '127.0.0.1'
    return ip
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
    server_address = (get_local_ip(), 65431)

    try:
        client_socket.connect(server_address)
        print(f"Connected to server at {server_address[0]}:{server_address[1]}")

        choice = input("Do you want to SIGNUP or LOGIN? ").upper()
        client_socket.sendall(choice.encode())
        
        if choice == "SIGNUP":
            username = input("Choose a username: ")
            password = input("Choose a password: ")
            client_socket.sendall(f"{username} {password}".encode())
            response = client_socket.recv(1024).decode()
            if response == "USER_EXISTS":
                print("Username already exists.")
                return
            print("Sign-up successful. Please log in.")

        elif choice == "LOGIN":
            username = input("Username: ")
            password = input("Password: ")
            client_socket.sendall(f"{username} {password}".encode())
            response = client_socket.recv(1024).decode()
            if response == "LOGIN_FAIL":
                print("Invalid credentials.")
                return
            print("Login successful.")

        receive_thread = threading.Thread(target=receive_messages, args=(client_socket,))
        receive_thread.start()

        print("Commands: MSG, FILE [filename], GROUP [CREATE|JOIN|LEAVE] [groupname], DISCONNECT")
        
        while True:
            command = input(f"{username}: ")
            if command.strip().lower() == 'exit':
                client_socket.sendall("DISCONNECT".encode())
                break
            elif command.startswith("FILE"):
                filename = command.split()[1]
                if os.path.exists(filename):
                    file_size = os.path.getsize(filename)
                    client_socket.sendall(f"FILE {filename} {file_size}".encode())
                    with open(filename, 'rb') as f:
                        client_socket.sendall(f.read())
                else:
                    print(f"{filename} does not exist.")
            elif command:
                client_socket.sendall(command.encode())
            else:
                print("Empty message, please type something.")

    except ConnectionRefusedError:
        print("Failed to connect to the server. Is the server running?")
    finally:
        client_socket.close()

if __name__ == "__main__":
    start_client()
