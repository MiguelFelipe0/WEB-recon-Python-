# WEB-recon-Python

# Ferramenta Web Recon (Python)


Ferramenta de reconhecimento e enumeração automatizada desenvolvida em Python puro, utilizando apenas bibliotecas nativas (`socket`, `urllib.request` e `sys`).

Desenvolvi este projeto com o foco de entender na prática como os protocolos de rede se comunicam por baixo dos panos. Em vez de depender apenas de ferramentas prontas do mercado, o objetivo aqui foi construir cada etapa do zero para consolidar fundamentos de Python, manipulação de sockets, tratamento de erros e automação em ambientes de laboratório (CTF).
O script foi colocado em prática no meu ambiente local com base no meu estudo atual em Python.

---

## Objetivos do Script (Etapa por Etapa)

Ao estruturar este código, busquei resolver e demonstrar quatro pontos essenciais de uma rotina de reconhecimento:

1. **Automatizar a Resolução de Alvos (DNS):**
   O objetivo inicial foi tornar o script dinâmico via linha de comando (`sys.argv`), permitindo que ele receba tanto um domínio quanto um IP e converta automaticamente para o endereço IPv4 correto antes de iniciar os testes.

2. **Entender Conexões TCP e Banner Grabbing na Prática:**
   Em vez de usar ferramentas prontas como o Nmap, criei um loop utilizando sockets brutos (`socket`) para testar manualmente o estado de portas específicas (`21, 22, 80, 2121, 2222, 8080`). O objetivo aqui foi capturar banners de serviços que respondem de imediato e tratar portas web silenciosas sem travar a execução do programa.

3. **Simular Enumeração de Diretórios Web (Brute-Force):**
   Como servidores web não entregam informações sozinhos na conexão inicial, o objetivo desta etapa foi automatizar requisições HTTP usando uma `wordlist.txt` de exemplo para descobrir rotas ocultas (como diretórios de backup). Aqui, o foco técnico foi aplicar tratamento de exceções (`try/except`) para ignorar erros `404` e exibir apenas o código HTML das páginas que realmente existem (`HTTP 200`).

4. **Interagir Diretamente com Protocolos (FTP via Socket Bruto):**
   Para fechar o fluxo do laboratório, o objetivo final foi provar o acesso ao serviço descoberto na porta `2121` enviando comandos de autenticação (`USER` e `PASS`) diretamente em bytes pela rede, entendendo como ocorre a troca de mensagens entre cliente e servidor sem bibliotecas prontas de FTP.

---

**AVISO**

Este projeto foi desenvolvido exclusivamente para fins educacionais e prática em ambientes de laboratório controlados e devidamente autorizados. O uso desta ferramenta contra alvos sem permissão explícita é ilegal.
