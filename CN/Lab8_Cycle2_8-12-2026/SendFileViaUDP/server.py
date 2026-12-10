import socket
import os

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind((HOST, PORT))
    print(f"UDP server listening on {HOST}:{PORT}")
    while True:
        data, addr = s.recvfrom(1024)
        filename = data.decode()
        print(f"Received request for: {filename} from {addr}")
        if os.path.isfile(filename):
            with open(filename, 'rb') as f:
                content = f.read()
            s.sendto(content, addr)
        else:
            s.sendto(b"ERROR: File not found.", addr)