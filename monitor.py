import hashlib
import json
import os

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


def verificar():

    antigo = carregar_hashes()

    atual = gerar_hashes()

    for arquivo in atual:

        if arquivo not in antigo:

            print(f"[NOVO] {arquivo}")

            bc.adicionar_bloco(f"Arquivo criado: {arquivo}")

        elif antigo[arquivo] != atual[arquivo]:

            print(f"[ALTERADO] {arquivo}")

            bc.adicionar_bloco(f"Arquivo alterado: {arquivo}")

    for arquivo in antigo:

        if arquivo not in atual:

            print(f"[REMOVIDO] {arquivo}")

            bc.adicionar_bloco(f"Arquivo removido: {arquivo}")

    salvar_hashes(atual)


if __name__ == "__main__":

    verificar()
