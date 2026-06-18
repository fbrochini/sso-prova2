import os
import sys

# Adiciona a raiz do projeto ao PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from blockchain.blockchain import Blockchain

bc = Blockchain()

bc.adicionar_bloco("Backup criptografado executado com sucesso.")
