from socket import *
from threading import *
from time import sleep
import random
serverport = 12345
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', serverport))
serverSocket.listen(2)



print("The server is ready to receive")

def ServerCommunication(ConnectionSocketLocal):
    while True:

            message = ConnectionSocketLocal.recv(1024).decode().strip()
            
            value=1
            match message.lower():
                case "random":
                    ConnectionSocketLocal.send("input numbers in format: n n".encode())
                    waiting = True
                    while waiting:
                        message = ConnectionSocketLocal.recv(1024).decode().strip()
                        message = message.split(" ")
                        print(message)
                        number1=int (message[0])
                        number2=int (message[1])
                        ConnectionSocketLocal.send(f"random number between {number1} and {number2} is {random.randint(int(number1), int(number2))}".encode())
                        waiting = False
                case "add":
                    ConnectionSocketLocal.send("input numbers in format: n n".encode())
                    waiting = True
                    while waiting:
                        message = ConnectionSocketLocal.recv(1024).decode().strip()
                        message = message.split(" ")
                        number1=int (message[0])
                        number2=int (message[1])
                        ConnectionSocketLocal.send(f"addition of {number1} and {number2} is {number1+number2}".encode())
                        waiting = False
                        
                case "subtract":
                    ConnectionSocketLocal.send("input numbers in format: n n".encode())
                    waiting = True
                    while waiting:
                        message = ConnectionSocketLocal.recv(1024).decode().strip()
                        message = message.split(" ")
                        number1=int (message[0])
                        number2=int (message[1])

                        ConnectionSocketLocal.send(f"subtraction of {number1} and {number2} is {number1-number2}".encode())
                        waiting = False
                case "exit":
                    ConnectionSocketLocal.close()
                    break
                    
                case default:
                    
                    ConnectionSocketLocal.send("Invalid input".encode())
while True:
    ConnectionSocket, addr= serverSocket.accept()
    Thread(target=ServerCommunication, args=(ConnectionSocket,)).start()

