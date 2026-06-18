import os
import subprocess
from datetime import datetime

from blockchain.blockchain import Blockchain

bc = Blockchain()

PASTA = "auditoria/relatorios"

os.makedirs(PASTA, exist_ok=True)

data = datetime.now().strftime("%Y%m%d_%H%M%S")

arquivo = os.path.join(PASTA, f"auditoria_{data}.txt")


def executar(comando):

    try:
        resultado = subprocess.run(
            comando,
            shell=True,
            capture_output=True,
            text=True
        )

        return resultado.stdout

    except Exception as e:

        return str(e)


with open(arquivo, "w") as f:

    f.write("=====================================\n")
    f.write("SECURECHAIN AUDIT\n")
    f.write("Relatório de Auditoria\n")
    f.write("=====================================\n\n")

    f.write(f"Data: {datetime.now()}\n\n")

    f.write("========== WHO ==========\n")
    f.write(executar("who"))

    f.write("\n========== LAST ==========\n")
    f.write(executar("last"))

    f.write("\n========== SS ==========\n")
    f.write(executar("ss -tulpn"))

    f.write("\n========== IP A ==========\n")
    f.write(executar("ip a"))


bc.adicionar_bloco(
    f"Relatório de auditoria gerado: {os.path.basename(arquivo)}"
)

print()

print("Relatório gerado com sucesso!")

print(arquivo)
