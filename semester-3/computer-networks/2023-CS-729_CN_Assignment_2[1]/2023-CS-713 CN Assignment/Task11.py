import asyncio

async def tcp_client(host, port):
    reader, writer = await asyncio.open_connection(host, port)

    try:
        message = "Hello, Server!"
        print(f"Sending: {message}")
        writer.write(message.encode())
        await writer.drain()  
        data = await reader.read(100)  
        print(f"Received: {data.decode()}")
    
    except Exception as e:
        print(f"An error occurred: {e}")
    
    finally:
        print("Closing the connection")
        writer.close()
        await writer.wait_closed()

async def main():
    await tcp_client('127.0.0.1', 8888) 

if __name__ == '__main__':
    asyncio.run(main())