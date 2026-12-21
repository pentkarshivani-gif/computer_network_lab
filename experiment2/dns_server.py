import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_socket.bind(('127.0.0.1', 12345))

print("DNS Server started")

while True:
    domain, client_address = server_socket.recvfrom(1024)
    domain = domain.decode()

    print("Received domain:", domain)

    ip_address = socket.gethostbyname(domain)

    server_socket.sendto(ip_address.encode(), client_address)