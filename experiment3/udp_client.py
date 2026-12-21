import socket
# create UDP socket 
client_socket=socket.socket(
socket.AF_INET,
socket.SOCK_DGRAM
)
#seerver IP address and port
server_address=('127.0.0.1',12345)
print("UDP client started")
while True:
    message=input("Enter message(exit to quit):")
    if message.lower()=="exit":
        break
    #send message to server
    client_socket.sendto(message.encode(),server_address)
    #Receive server response
    response,server = client_socket.recvfrom(1024)
    print("server response:",response.decode())
client_socket.close()