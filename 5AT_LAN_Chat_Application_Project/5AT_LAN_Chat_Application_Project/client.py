import socket
import threading

# Simple LAN Chat Client
# Usage: Run this on a client machine, enter the server's LAN IP when prompted.

def receive_messages(client):
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if message == 'NICK':
                # server asked for nickname; send it
                client.send(nickname.encode('utf-8'))
            else:
                print(message)
        except:
            print("❌ Connection error. Exiting receive loop.")
            client.close()
            break

def send_messages(client):
    while True:
        try:
            msg = input()
            if msg.strip() == "":
                continue
            message = f"{nickname}: {msg}"
            client.send(message.encode('utf-8'))
        except:
            print("❌ Connection error. Exiting send loop.")
            client.close()
            break

if __name__ == "__main__":
    nickname = input("Choose your nickname: ").strip()
    server_ip = input("Enter server IP address (LAN IP): ").strip()
    PORT = 5000

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect((server_ip, PORT))
    except Exception as e:
        print(f"❌ Could not connect to server: {e}")
        raise SystemExit

    # Start receiver thread
    recv_thread = threading.Thread(target=receive_messages, args=(client,), daemon=True)
    recv_thread.start()

    # Start sending messages (main thread)
    send_messages(client)