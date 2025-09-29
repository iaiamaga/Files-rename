import os
import glob
import re
from datetime import datetime

# Configurações
diretorio = "/Users/Iara/Pictures/2025"
extensoes = ("*.jpg", "*.jpeg", "*.png", "*.mp4", "*.mov", "*.avi", "*.mkv")

def extrair_data_do_nome(nome_arquivo):
    """
    Tenta extrair a data do nome do arquivo.
    Procura por padrões comuns de data.
    """
    padroes_data = [
        r'(\d{4}-\d{2}-\d{2})',      # YYYY-MM-DD
        r'(\d{4}\d{2}\d{2})',        # YYYYMMDD
        r'(\d{2}-\d{2}-\d{4})',      # DD-MM-YYYY
        r'(\d{2}\.\d{2}\.\d{4})',    # DD.MM.YYYY
    ]
    
    for padrao in padroes_data:
        match = re.search(padrao, nome_arquivo)
        if match:
            data_str = match.group(1)
            # Tenta converter para formato padrão
            try:
                if '-' in data_str:
                    if len(data_str) == 10:  # YYYY-MM-DD
                        data = datetime.strptime(data_str, '%Y-%m-%d')
                    else:  # DD-MM-YYYY
                        data = datetime.strptime(data_str, '%d-%m-%Y')
                elif '.' in data_str:  # DD.MM.YYYY
                    data = datetime.strptime(data_str, '%d.%m.%Y')
                else:  # YYYYMMDD
                    data = datetime.strptime(data_str, '%Y%m%d')
                
                return data.strftime('%d-%m-%Y')   
            except ValueError:
                continue
    
    return None

def renomear_apenas_datas():
    """
    Renomeia os arquivos mantendo apenas a data + número sequencial
    """
    arquivos = []
    for ext in extensoes:
        arquivos.extend(glob.glob(os.path.join(diretorio, ext)))
    
    arquivos.sort(key=os.path.getmtime)
    
    contadores = {}  # Para controlar números por data
    
    print("=== INICIANDO RENOMEAÇÃO ===")
    
    for arquivo_original in arquivos:
        nome_original = os.path.basename(arquivo_original)
        extensao = os.path.splitext(arquivo_original)[1].lower()
        
        # Extrai data do nome original
        data = extrair_data_do_nome(nome_original)
        
        if data:
            # Cria contador único para cada data
            if data not in contadores:
                contadores[data] = 1
            else:
                contadores[data] += 1
            
            # Pega o número sequencial
            numero = contadores[data]
            
            # Monta o nome limpo: DATA_NUMERO.extensao
            novo_nome = f"{data}_{numero:03d}{extensao}"
            caminho_novo = os.path.join(diretorio, novo_nome)
            
            # Renomeia
            try:
                os.rename(arquivo_original, caminho_novo)
                print(f"✓ {nome_original} -> {novo_nome}")
            except Exception as e:
                print(f"✗ Erro em {nome_original}: {e}")
        else:
            print(f"⚠ Data não detectada: {nome_original}")
    
    print(f"\n✅ Renomeação concluída! {len(arquivos)} arquivos processados.")

# FLUXO PRINCIPAL SIMPLES
if __name__ == "__main__":
    print("=== ORGANIZADOR SIMPLES - SÓ DATAS ===")
    print("Este script vai renomear todos os arquivos para: DATA_001.extensao")
    
    confirmacao = input("Confirmar renomeação? (s/n): ")
    if confirmacao.lower() == 's':
        renomear_apenas_datas()
    else:
        print("Renomeação cancelada.")