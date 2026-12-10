import socket
import os
HOST = '127.0.0.1'
PORT = 65432
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Server listening on {HOST}:{PORT}")
    conn, addr = s.accept()
    with conn:
        print(f"Connected by {addr}")
        filename = conn.recv(1024).decode()
        print(f"Client Requested: {filename}")
        if os.path.isfile(filename):
            with open(filename, 'r') as f:
                content = f.read()
            conn.sendall(content.encode())
        else:
            conn.sendall(b"ERROR: File not found.")