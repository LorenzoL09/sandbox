import socket 

#1. creazione della socket 
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)


local_host = "127.0.0.1"
local_port= 8000

#2. binding = associare la socket all'ip e alla porta
s.bind( (local_host, local_port ) )
print(f'socket creata e associata a 127.0.0.1:{local_port}')

#3. ascolto (listen)
s.listen(10)
print("socket in ascolto")

#4. accettare la connessione 
print("attesa...")
conn, addr = s.accept()
ip_remote = addr[0]
port_remote = str(addr[1])
print(f'connessione da {ip_remote}:{port_remote}')

#5. ricezione del messaggio
while True:
    msg = conn.recv(4096).strip()
    msg=msg.decode()
    if msg == "exit":
        break
    
    print(f'Client: {msg}')

    inviato=False
    while inviato == False:
        risposta = input(">> ").strip()
        if risposta!="":
            conn.sendall(risposta.encode())
            inviato = True
        if msg == 'exit':
            break

#.6 chiusura delle socket  
conn.close()
s.close() 