# socket_client.py
import socket
from conf import SERVER_HOST, SERVER_PORT, PROMPT, QUIT_COMMAND, END_MARKER

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((SERVER_HOST, SERVER_PORT))

welcome = client.recv(4096).decode()
print(welcome.replace(END_MARKER, "").strip())

try:
    while True:
        query = input(PROMPT)
        client.sendall((query + "\n").encode())
        
        response = ""
        while True:
            chunk = client.recv(1024).decode()
            response += chunk
            if END_MARKER in response:
                break
        
        # nettoyage
        response = response.replace(END_MARKER, "").strip()
        print(response)
        
        if query.lower() == QUIT_COMMAND:
            break

finally:
    client.close()