import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_address = ('127.0.0.1', 12345)

print("DNS Client started")

while True:
    domain = input("Enter domain name (exit to quit): ")

    if domain == "exit":
        break

    client_socket.sendto(domain.encode(), server_address)

    ip_address, server = client_socket.recvfrom(1024)

    print("IP Address:", ip_address.decode())

client_socket.close()