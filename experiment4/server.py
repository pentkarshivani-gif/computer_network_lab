
import socket
import json
import os

HOST = "0.0.0.0"
PORT = 5000

def receive_data(conn, size):
    data = b""
    while len(data) < size:
        packet = conn.recv(min(4096, size - len(data)))
        if not packet:
            raise ConnectionError("Connection lost")
        data += packet
    return data

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((HOST, PORT))
server.listen(5)

print("TCP Server started...")
print("Waiting for client connection...")

os.makedirs("received_files", exist_ok=True)

while True:
    conn, addr = server.accept()

    with conn:
        print("\nConnected by:", addr)

        try:
            header = conn.recv(1024)
            details = json.loads(header.decode())

            size = details["size"]
            data = receive_data(conn, size)

            if details["type"] == "text":
                print("Received message:", data.decode())
                conn.sendall(b"Message received successfully")

            elif details["type"] == "file":
                filename = os.path.basename(details["filename"])
                path = os.path.join("received_files", filename)

                with open(path, "wb") as file:
                    file.write(data)

                print("File received:", filename)
                conn.sendall(b"File received successfully")

        except Exception as e:
            print("Error:", e)

print("Server stopped.")
