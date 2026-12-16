import socket
import threading

HOST = "127.0.0.1"
PORT = 55555


# ---------------- SERVER ----------------
def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()

    clients = []
    nicknames = []

    def broadcast(message):
        for client in clients[:]:
            try:
                client.sendall(message)
            except OSError:
                pass  # that client's own thread will clean it up

    def handle(client):
        while True:
            try:
                message = client.recv(1024)
            except OSError:
                message = b""
            if not message:
                break
            broadcast(message)

        if client in clients:
            index = clients.index(client)
            clients.remove(client)
            nickname = nicknames.pop(index)
            client.close()
            broadcast(f"{nickname} left the chat!".encode("utf-8"))

    def receive():
        print("Server is running and listening...")
        while True:
            client, address = server.accept()
            print(f"Connected with {str(address)}")

            client.send("NICK".encode("utf-8"))
            nickname = client.recv(1024).decode("utf-8")
            nicknames.append(nickname)
            clients.append(client)

            print(f"Nickname of client is {nickname}")
            broadcast(f"{nickname} joined the chat!".encode("utf-8"))
            client.send("Connected to server!".encode("utf-8"))

            thread = threading.Thread(target=handle, args=(client,))
            thread.start()

    receive()


# ---------------- CLIENT ----------------
def start_client():
    nickname = input("Choose your nickname: ")

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))

    def receive():
        while True:
            try:
                message = client.recv(1024).decode("utf-8")
                if message == "NICK":
                    client.send(nickname.encode("utf-8"))
                else:
                    print(message)
            except Exception as e:
                print("Error:", e)
                client.close()
                break

    def write():
        while True:
            message = f"{nickname}: {input('')}"
            client.send(message.encode("utf-8"))

    receive_thread = threading.Thread(target=receive)
    receive_thread.start()

    write_thread = threading.Thread(target=write)
    write_thread.start()


# ---------------- MAIN ----------------
if __name__ == "__main__":
    mode = input("Do you want to start as (s)erver or (c)lient? ").lower()
    if mode.startswith("s"):
        start_server()
    else:
        start_client()
