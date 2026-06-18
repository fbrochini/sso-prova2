#!/bin/bash

DATA=$(date +"%Y%m%d_%H%M%S")

ARQUIVO="backup_${DATA}.tar.gz"

DESTINO="backup/arquivos"
SENHA="SecureChain2026"

mkdir -p "$DESTINO"

tar -czf "$DESTINO/$ARQUIVO" documentos

openssl enc -aes-256-cbc \
-salt \
-pbkdf2 \
-in "$DESTINO/$ARQUIVO" \
-out "$DESTINO/$ARQUIVO.enc" \
-k "$SENHA"

rm "$DESTINO/$ARQUIVO"

./venv/bin/python -m backup.registrar_backup

echo "[$(date)] Backup realizado com sucesso." >> logs/backup.log

echo "Arquivo: $ARQUIVO.enc" >> logs/backup.log

echo "Tamanho: $(du -h "$DESTINO/$ARQUIVO.enc" | cut -f1)" >> logs/backup.log

echo "--------------------------------" >> logs/backup.log

echo "Backup concluído."
