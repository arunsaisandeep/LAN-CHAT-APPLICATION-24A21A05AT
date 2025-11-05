import socket
import threading

# Simple LAN Chat Server
# Usage: Run this on the host machine. Clients will connect using the host's LAN IP and port 5000.

HOST = '0.0.0.0'  # Listen on all interfaces
PORT = 5000
ADDR = (HOST, PORT)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(ADDR)
server.listen()

clients = []
nicknames = []

def broadcast(message, _client=None):
    """Send message to all connected clients."""
    for client in clients:
        try:
            # avoid sending the raw connected signal back to sender, but we send everything here
            client.send(message)
        except:
            pass

def handle_client(client):
    """Receive messages from a client and broadcast them."""
    while True:
        try:
            message = client.recv(1024)
            if not message:
                break
            broadcast(message, client)
        except:
            # Client disconnected unexpectedly
            if client in clients:
                index = clients.index(client)
                nickname = nicknames[index] if index < len(nicknames) else "Unknown"
                clients.remove(client)
                if index < len(nicknames):
                    nicknames.pop(index)
                client.close()
                broadcast(f"[Server]: {nickname} has left the chat.".encode('utf-8'))
            break

def receive_connections():
    print("🚀 Server started. Waiting for connections...")
    while True:
        client, address = server.accept()
        print(f"✅ Connected with {address}")
        # Ask for nickname
        client.send("NICK".encode('utf-8'))
        try:
            nickname = client.recv(1024).decode('utf-8')
        except:
            client.close()
            continue
        nicknames.append(nickname)
        clients.append(client)
        print(f"Nickname: {nickname}")
        broadcast(f"[Server]: {nickname} joined the chat.".encode('utf-8'))
        client.send("Connected to the LAN chat server!".encode('utf-8'))
        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

if __name__ == "__main__":
    try:
        receive_connections()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        for c in clients:
            try:
                c.close()
            except:
                pass
        server.close()
        print("Server closed.")