import hashlib
import json
import os
import time

from blockchain.blockchain import Blockchain

DIRETORIO = "documentos"
ARQUIVO_HASH = "logs/hashes.json"

bc = Blockchain()


def calcular_hash(arquivo):
    sha = hashlib.sha256()

    with open(arquivo, "rb") as f:
        while True:
            bloco = f.read(4096)

            if not bloco:
                break

            sha.update(bloco)

    return sha.hexdigest()


def gerar_hashes():

    hashes = {}

    if not os.path.exists(DIRETORIO):
        os.makedirs(DIRETORIO)

    for arquivo in os.listdir(DIRETORIO):

        caminho = os.path.join(DIRETORIO, arquivo)

        if os.path.isfile(caminho):
            hashes[arquivo] = calcular_hash(caminho)

    return hashes


def salvar_hashes(hashes):

    with open(ARQUIVO_HASH, "w") as f:
        json.dump(hashes, f, indent=4)


def carregar_hashes():

    if not os.path.exists(ARQUIVO_HASH):
        return {}

    with open(ARQUIVO_HASH, "r") as f:
        return json.load(f)


def registrar(evento):

    print("\n===================================")
    print("SECURECHAIN AUDIT")
    print("===================================")
    print(evento)
    print("Evento registrado na Blockchain.")
    print("===================================\n")

    bc.adicionar_bloco(evento)


def verificar():

    antigo = carregar_hashes()
    atual = gerar_hashes()

    for arquivo in atual:

        if arquivo not in antigo:

            registrar(
                f"Arquivo criado: {arquivo}\n"
                f"Hash: {atual[arquivo]}"
            )

        elif antigo[arquivo] != atual[arquivo]:

            registrar(
                f"Arquivo alterado: {arquivo}\n"
                f"Hash antigo: {antigo[arquivo]}\n"
                f"Hash novo: {atual[arquivo]}"
            )

    for arquivo in antigo:

        if arquivo not in atual:

            registrar(
                f"Arquivo removido: {arquivo}\n"
                f"Hash anterior: {antigo[arquivo]}"
            )

    salvar_hashes(atual)


if __name__ == "__main__":

    print("===================================")
    print("SecureChain Audit")
    print("Monitor de Integridade iniciado...")
    print("Verificando arquivos a cada 10 segundos.")
    print("Pressione CTRL+C para encerrar.")
    print("===================================")

    try:

        while True:

            verificar()

            time.sleep(10)

    except KeyboardInterrupt:

        print("\nMonitor encerrado.")
