from socket import *
serverName = '127.0.0.1'
serverPort = 12345
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName,serverPort))
#sentence = input("Input Command")
#clientSocket.send(sentence.encode())
#modifiedSentence = clientSocket.recv(1024)
#print("From Server:" , modifiedSentence.decode())
while True:
    sentence = input("Input Command")
    clientSocket.send(sentence.encode())
    
    modifiedSentence = clientSocket.recv(1024)
    print("From Server:" , modifiedSentence.decode())
    sentence = input("Input numbers in format: n n or 'exit' to end")
    clientSocket.send(sentence.encode())
    
    modifiedSentence = clientSocket.recv(1024)
    print("From Server:" , modifiedSentence.decode())

clientSocket.close()
