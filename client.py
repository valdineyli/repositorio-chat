import socket
import threading

HOST = input("Digite o IP do servidor: ")
PORT = 5000

def receber(sock):
    while True:
        try:
            msg = sock.recv(1024).decode()
            print(msg)
        except:
            print("Conexão perdida com o servidor.")
            break

def main():
    

    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    cliente.connect((HOST, PORT))
    
    nome = input("Seu nome: ")

    thread = threading.Thread(target=receber, args=(cliente,))
    thread.start()

    while True:
        msg = input()
        mensagem_final = f"{nome}: {msg}"
        cliente.send(mensagem_final.encode())

if __name__ == "__main__":
    main()
