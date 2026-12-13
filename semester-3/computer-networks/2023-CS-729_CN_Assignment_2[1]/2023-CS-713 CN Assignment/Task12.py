import asyncio
import os
import socket

MAX_FILE_SIZE = 10 * 1024 * 1024
SECRET_PASSWORD = "securepassword"

async def handle_server_connection(reader, writer):
    try:
        password = await reader.read(1024)
        password = password.decode()

        if password != SECRET_PASSWORD:
            writer.write(b"Error: Incorrect password.")
            await writer.drain()
            print("Authentication failed.")
            writer.close()
            return
        
        print("Client authenticated successfully.")

        command = await reader.read(1024)
        command = command.decode()

        if command.startswith('DOWNLOAD'):
            await handle_download(reader, writer, command)
        elif command.startswith('DELETE'):
            await handle_delete(reader, writer, command)
        elif command.startswith('RENAME'):
            await handle_rename(reader, writer, command)
        else:
            writer.write(b"Invalid command.")
            await writer.drain()
            print(f"Invalid command received: {command}")
    except Exception as e:
        print(f"Error occurred: {e}")
    finally:
        writer.close()

async def handle_download(reader, writer, command):
    file_name = command.split(' ')[1]
    
    if not os.path.exists(file_name):
        writer.write(b"Error: File not found.")
        await writer.drain()
        print(f"File '{file_name}' not found.")
        writer.close()
        return

    file_size = os.path.getsize(file_name)
    writer.write(str(file_size).encode())
    await writer.drain()

    with open(file_name, 'rb') as file:
        total_sent = 0
        while chunk := file.read(1024):
            writer.write(chunk)
            total_sent += len(chunk)
            await writer.drain()
            progress = (total_sent / file_size) * 100
            print(f"Progress: {progress:.2f}% for file '{file_name}'")
    print(f"File '{file_name}' sent successfully.")

async def handle_delete(reader, writer, command):
    file_name = command.split(' ')[1]
    
    if not os.path.exists(file_name):
        writer.write(b"Error: File not found.")
        await writer.drain()
        print(f"File '{file_name}' not found.")
        writer.close()
        return

    try:
        os.remove(file_name)
        writer.write(f"File '{file_name}' deleted successfully.".encode())
        await writer.drain()
        print(f"File '{file_name}' deleted successfully.")
    except Exception as e:
        writer.write(f"Error deleting file '{file_name}': {e}".encode())
        await writer.drain()
        print(f"Error deleting file '{file_name}': {e}")

async def handle_rename(reader, writer, command):
    try:
        parts = command.split(' ')
        old_name = parts[1]
        new_name = parts[2]

        if not os.path.exists(old_name):
            writer.write(b"Error: File not found.")
            await writer.drain()
            print(f"File '{old_name}' not found.")
            writer.close()
            return

        os.rename(old_name, new_name)
        writer.write(f"File renamed from '{old_name}' to '{new_name}'.".encode())
        await writer.drain()
        print(f"File renamed from '{old_name}' to '{new_name}'.")
    except Exception as e:
        writer.write(f"Error renaming file: {e}".encode())
        await writer.drain()
        print(f"Error renaming file: {e}")

async def start_server():
    server = await asyncio.start_server(handle_server_connection, 'localhost', 12345)
    addr = server.sockets[0].getsockname()
    print(f"Server listening on {addr}")
    
    async with server:
        await server.serve_forever()

async def start_client():
    reader, writer = await asyncio.open_connection('localhost', 12345)

    password = input("Enter password to authenticate: ")
    writer.write(password.encode())
    await writer.drain()

    auth_response = await reader.read(1024)
    auth_response = auth_response.decode()
    if auth_response != "Error: Incorrect password.":
        print("Authenticated successfully.")
    else:
        print("Authentication failed.")
        writer.close()
        return

    while True:
        command = input("Enter command (DOWNLOAD <filename>, DELETE <filename>, RENAME <oldname> <newname>): ")
        writer.write(command.encode())
        await writer.drain()

        response = await reader.read(1024)
        response = response.decode()
        print(response)

        if command.lower() == 'exit':
            break

    writer.close()

if __name__ == "__main__":
    choice = input("Run as Server (s) or Client (c): ").lower()
    if choice == 's':
        asyncio.run(start_server())
    elif choice == 'c':
        asyncio.run(start_client())
