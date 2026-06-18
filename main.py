import os


def executar(comando):

    print("\n" + "=" * 50)

    os.system(comando)

    print("=" * 50)


while True:

    print("\n")
    print("=" * 50)
    print("         SECURECHAIN AUDIT")
    print("=" * 50)
    print("1 - Sistema de Login")
    print("2 - Monitorar Integridade")
    print("3 - Executar Backup")
    print("4 - Auditoria do Sistema")
    print("5 - Validar Blockchain")
    print("6 - Sair")
    print("=" * 50)

    opcao = input("Escolha uma opção: ")

    if opcao == "1":

        executar("python menu.py")

    elif opcao == "2":

        executar("python monitor.py")

    elif opcao == "3":

        executar("./backup/backup.sh")

    elif opcao == "4":

        executar("python -m auditoria.auditor")

    elif opcao == "5":

        executar("python validar_blockchain.py")

    elif opcao == "6":

        print("\nEncerrando o SecureChain Audit...")

        break

    else:

        print("\nOpção inválida.")
