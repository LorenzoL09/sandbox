import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
remote_ip = input("inserisci l'ip con il quale vuoi avviare una connessione: ")
remote_port = 8000
s.connect((remote_ip, remote_port))
print(f"Connesso al server {remote_ip}:{remote_port}")

try:
    while True:
        msg = ""
        while not msg:
            msg = input('>> ').strip()
        s.sendall(msg.encode())
        if msg == 'exit':
            break
        data = s.recv(4096)
        if not data:
            break
        risp = data.decode().strip()
        if risp == 'exit':
            break
        print(f"Server: {risp}")

except KeyboardInterrupt:
    print("Chiusura CTRL-C")
    try:
        s.sendall(b'exit')
    except OSError:
        pass

finally:
    s.close()
