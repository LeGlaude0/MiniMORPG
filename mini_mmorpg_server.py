import socket
from threading import Thread

HOST = '0.0.0.0'
PORT = 5555

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

def new_client(conn,addr):
    while True:
        try:
            msg = conn.recv(2048)
            print(msg.decode())
            msg = msg.decode() + ' Reçu 5/5'
            conn.sendall(msg.encode())
        except:
            break
    print('Connexion perdue avec', addr)    
    conn.close()

s.bind((HOST, PORT))
s.listen(5)

while True:
    conn, addr = s.accept()
    print('Connexion établie avec', addr)
    Thread(target=new_client, args=(conn,addr)).start()

s.close()



