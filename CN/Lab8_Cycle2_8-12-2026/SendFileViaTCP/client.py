import socket
HOST = '127.0.0.1'
PORT = 65432
filename = input("Enter filename to request: ")
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    s.sendall(filename.encode())
    data = s.recv(4096).decode()
    print("Received from server:")
    print(data)