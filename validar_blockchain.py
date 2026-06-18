from blockchain.blockchain import Blockchain


def main():

    bc = Blockchain()

    status, mensagem = bc.validar()

    print("=" * 40)
    print("SECURECHAIN AUDIT")
    print("=" * 40)

    if status:
        print("STATUS: OK")
    else:
        print("STATUS: FALHA")

    print(mensagem)


if __name__ == "__main__":
    main()
