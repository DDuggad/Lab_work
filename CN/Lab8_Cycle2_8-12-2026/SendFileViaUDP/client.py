import socket
HOST = '127.0.0.1'
PORT = 65432
filename = input("Enter filename to request: ")
with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as cs:
    cs.sendto(filename.encode(), (HOST, PORT))
    data, _ = cs.recvfrom(4096)
    print("Received from server:")
    print(data.decode())