# Varredura completa
import socket
import urllib.request
import sys

# Resolução de DNS
ip_alvo = sys.argv[1]
ip = socket.gethostbyname(ip_alvo)
print(f"O IP do alvo é: {ip}")

# PortScan e Banner Grabbing
portas = [21, 22, 80, 2121, 2222, 8080]

for porta in portas:
    meu_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    meu_socket.settimeout(1.5)
    conexao = meu_socket.connect_ex((ip, porta))

    if conexao == 0:
        try:
            msg_string = meu_socket.recv(1024).decode("utf-8")
            print(f"Porta {porta} aberta. Banner: {msg_string}")
        except:
            print(f"Porta {porta} aberta.")
    meu_socket.close()

# Buscar Sub-Diretórios
with open("wordlist.txt", "r") as arquivo:
    for sub_dir in arquivo:
        diretorios = sub_dir.strip()
        # Encaixando cada subdiretório no diretório principal
        url = f"http://{ip}:8080/{diretorios}"

        try:
            resposta = urllib.request.urlopen(url)
            print(f"Encontrado: {url}")
            # Decodificando o HTML e exibindo
            print(resposta.read().decode("utf-8"))
        except:
            pass  # Se for outro código de resposta, passa para a próxima palavra

# Enviando credenciais para o FTP - Descoberto na etapa anterior
try:
    meu_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    meu_socket.settimeout(3.0)
    meu_socket.connect((ip, 2121))
    banner = meu_socket.recv(1024).decode("utf-8")
    print(banner)

    # Enviando a credencial de usuário em bytes
    meu_socket.send(b"USER operador\r\n")
    resp = meu_socket.recv(1024).decode("utf-8")
    print(resp)

    meu_socket.send(b"PASS lab2026\r\n")
    senha = meu_socket.recv(1024).decode("utf-8")
    print(senha)

    meu_socket.close()
except:
    print("Não foi possível conectar ao FTP na porta 2121.")