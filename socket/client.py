import socket 
#1. creazione della socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#2. connessione al server remoto
remote_ip = "127.0.0.1" 
remote_port = 8000
s.connect((remote_ip, remote_port))


while True:
    inviato = False
    #3. invio messaggio
    while inviato == False:
        msg = input(">> ").strip()
        if msg!="":
            s.sendall(msg.encode())
            inviato=True
        if msg == 'exit':
            break
    risposta = s.recv(4096).decode()

    if risposta == 'exit':
        break

    print(f'Server: {risposta}')


s.close()

