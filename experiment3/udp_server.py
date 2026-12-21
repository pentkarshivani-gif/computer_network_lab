import socket

# Create UDP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

# Bind server to IP and port
server_socket.bind(('127.0.0.1', 12345))

print("UDP server started")

while True:
    message, client_address = server_socket.recvfrom(1024)

    print("Client message:", message.decode())

    # Send response
    response = "Message received successfully!"
    server_socket.sendto(response.encode(), client_address)