import json
import os
import bcrypt

from blockchain.blockchain import Blockchain

ARQUIVO = "usuarios/usuarios.json"

bc = Blockchain()


def carregar():

    if not os.path.exists(ARQUIVO):
        return []

    with open(ARQUIVO, "r") as f:
        return json.load(f)


def salvar(lista):

    with open(ARQUIVO, "w") as f:
        json.dump(lista, f, indent=4)


def cadastrar(usuario, senha, perfil):

    usuarios = carregar()

    for u in usuarios:
        if u["usuario"] == usuario:
            print("Usuário já existe.")
            return

    senha_hash = bcrypt.hashpw(
        senha.encode(),
        bcrypt.gensalt()
    ).decode()

    usuarios.append({
        "usuario": usuario,
        "senha": senha_hash,
        "perfil": perfil
    })

    salvar(usuarios)

    bc.adicionar_bloco(f"Usuário {usuario} cadastrado")


def login(usuario, senha):

    usuarios = carregar()

    for u in usuarios:

        if u["usuario"] == usuario:

            if bcrypt.checkpw(
                senha.encode(),
                u["senha"].encode()
            ):

                bc.adicionar_bloco(
                    f"Login realizado por {usuario}"
                )

                return u

            bc.adicionar_bloco(
                f"Tentativa inválida de login ({usuario})"
            )

            return None

    bc.adicionar_bloco(
        f"Usuário inexistente ({usuario})"
    )

    return None
