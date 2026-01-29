#!/bin/bash
# Launcher para o Conciliador Sienge

# Entra na pasta do script (garante que os caminhos funcionem)
cd "$(dirname "$0")"

# Verifica se o arquivo sample.ofx ou outro ofx existe, 
# aqui podemos melhorar para pegar qualquer .ofx na pasta
OFX_FILE=$(ls *.ofx | head -n 1)

if [ -z "$OFX_FILE" ]; then
    echo "ERRO: Nenhum arquivo .OFX encontrado nesta pasta!"
    read -p "Pressione Enter para sair..."
    exit 1
fi

echo "Iniciando Conciliador Sienge para o arquivo: $OFX_FILE"
echo "-----------------------------------------------------"

# Ativa o ambiente virtual e roda o script (Modo Interativo)
source venv/bin/activate
python main.py

echo "-----------------------------------------------------"
echo "Concluído!"
read -p "Pressione Enter para fechar..."
