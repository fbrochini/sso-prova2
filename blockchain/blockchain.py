import hashlib
import json
import os
from datetime import datetime

ARQUIVO_BLOCKCHAIN = "blockchain/chain.json"


class Blockchain:

    def __init__(self):
        self.chain = []

        if os.path.exists(ARQUIVO_BLOCKCHAIN):
            with open(ARQUIVO_BLOCKCHAIN, "r") as arquivo:
                try:
                    self.chain = json.load(arquivo)
                except json.JSONDecodeError:
                    self.chain = []

        if len(self.chain) == 0:
            self.criar_bloco_genesis()

    def calcular_hash(self, bloco):

        dados = (
            str(bloco["id"]) +
            bloco["timestamp"] +
            bloco["evento"] +
            bloco["hash_anterior"]
        )

        return hashlib.sha256(dados.encode()).hexdigest()

    def criar_bloco_genesis(self):

        bloco = {
            "id": 1,
            "timestamp": datetime.now().isoformat(),
            "evento": "Bloco Genesis",
            "hash_anterior": "0"
        }

        bloco["hash_atual"] = self.calcular_hash(bloco)

        self.chain.append(bloco)

        self.salvar()

    def adicionar_bloco(self, evento):

        anterior = self.chain[-1]

        bloco = {
            "id": len(self.chain) + 1,
            "timestamp": datetime.now().isoformat(),
            "evento": evento,
            "hash_anterior": anterior["hash_atual"]
        }

        bloco["hash_atual"] = self.calcular_hash(bloco)

        self.chain.append(bloco)

        self.salvar()

    def salvar(self):

        with open(ARQUIVO_BLOCKCHAIN, "w") as arquivo:
            json.dump(self.chain, arquivo, indent=4)

    def validar(self):

        for i in range(len(self.chain)):

            bloco = self.chain[i]

            hash_calculado = self.calcular_hash({
                "id": bloco["id"],
                "timestamp": bloco["timestamp"],
                "evento": bloco["evento"],
                "hash_anterior": bloco["hash_anterior"]
            })

            if hash_calculado != bloco["hash_atual"]:
                return False, f"Bloco {bloco['id']} foi adulterado."

            if i > 0:

                anterior = self.chain[i - 1]

                if bloco["hash_anterior"] != anterior["hash_atual"]:
                    return False, (
                        f"Encadeamento quebrado entre os blocos "
                        f"{anterior['id']} e {bloco['id']}."
                    )

        return True, "Blockchain íntegra."
