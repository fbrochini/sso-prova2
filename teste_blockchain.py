from blockchain.blockchain import Blockchain

bc = Blockchain()

bc.adicionar_bloco("Sistema iniciado")

bc.adicionar_bloco("Usuário administrador realizou login")

bc.adicionar_bloco("Arquivo teste.txt criado")

print("Blockchain válida:", bc.validar())

for bloco in bc.chain:

    print(bloco)
