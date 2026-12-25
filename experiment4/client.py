
import socket
import json
import os

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect((HOST, PORT))
    print("Connected to TCP Server!")

    print("\n1. Send Text Message")
    print("2. Send File")

    choice = input("Enter your choice: ")

    if choice == "1":
        message = input("Enter message: ")
        data = message.encode()

        details = {
            "type": "text",
            "size": len(data)
        }

    elif choice == "2":
        filename = input("Enter file path: ")

        with open(filename, "rb") as file:
            data = file.read()

        details = {
            "type": "file",
            "filename": os.path.basename(filename),
            "size": len(data)
        }

    else:
        print("Invalid choice!")
        exit()

    header = json.dumps(details).encode()
    client.sendall(header)
    client.sendall(data)

    response = client.recv(1024)
    print("Server:", response.decode())

except Exception as e:
    print("Error:", e)

finally:
    client.close()
