import socket
import threading

HOST = "0.0.0.0"  
PORT = 5000       

clientes = []

def broadcast(msg, cliente_atual):
    for cliente in clientes:
        if cliente != cliente_atual:
            try:
                cliente.send(msg)
            except:
                clientes.remove(cliente)

def handle_client(cliente):
    while True:
        try:
            msg = cliente.recv(1024)
            broadcast(msg, cliente)
        except:
            clientes.remove(cliente)
            cliente.close()
            break

def main():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind((HOST, PORT))
    servidor.listen()

    print(f"Servidor rodando em {HOST}:{PORT}")

    while True:
        cliente, addr = servidor.accept()
        clientes.append(cliente)
        print(f"{addr} entrou no chat")
        
        thread = threading.Thread(target=handle_client, args=(cliente,))
        thread.start()

if __name__ == "__main__":
    main()
