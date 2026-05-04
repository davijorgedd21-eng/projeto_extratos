import pandas as pd
import re


# =========================================================
# 1. DETECÇÃO DO SEPARADOR DO CSV
# =========================================================
def detectar_sep(caminho):
    # Lê a primeira linha do arquivo para identificar o separador
    with open(caminho, 'r', encoding='utf-8') as f:
        linha = f.readline()

        if ';' in linha:
            return ';'
        elif ',' in linha:
            return ','

    # padrão fallback
    return ';'


# 2. IDENTIFICAÇÃO DO HEADER REAL DA TABELA
def encontrar_header(caminho):
    # Localiza onde começa a tabela de dados dentro do CSV
    with open(caminho, 'r', encoding='utf-8') as f:
        linhas = f.readlines()

    for i, linha in enumerate(linhas):
        l = linha.lower()

        # procura palavras-chave do extrato
        if 'data' in l and ('valor' in l or 'hist' in l):
            return i

    # fallback caso não encontre padrão
    return 0


# 3. LIMPEZA DE VALORES FINANCEIROS
def limpar_valor(v):
    # Converte valores no padrão brasileiro para float

    v = str(v)

    # remove separador de milhar
    v = v.replace('.', '')

    # ajusta separador decimal
    v = v.replace(',', '.')

    # remove caracteres inválidos
    v = re.sub(r'[^\d\-.]', '', v)

    try:
        return float(v)
    except:
        return None


# 4. PROCESSAMENTO PRINCIPAL DO EXTRATO
def padronizar_extrato(caminho_csv):

    # leitura inicial do arquivo
    sep = detectar_sep(caminho_csv)
    skip = encontrar_header(caminho_csv)

    df = pd.read_csv(
        caminho_csv,
        sep=sep,
        skiprows=skip,
        encoding='utf-8'
    )

    # padronização de colunas
    colunas = df.columns.str.lower().str.strip()

    mapa = {
        'data': 'Data Lançamento',
        'data lançamento': 'Data Lançamento',
        'histórico': 'Histórico',
        'historico': 'Histórico',
        'descrição': 'Descrição',
        'descricao': 'Descrição',
        'valor': 'Valor',
        'saldo': 'Saldo'
    }

    df.columns = [mapa.get(c, c) for c in colunas]

    # limpeza estrutural
    df = df.loc[:, ~df.columns.duplicated()]

    if 'Saldo' not in df.columns:
        df['Saldo'] = 0

    # limpeza de texto
    df['Histórico'] = df['Histórico'].astype(str).str.strip()

    # conversão de valores
    df['Valor'] = df['Valor'].apply(limpar_valor)
    df['Saldo'] = df['Saldo'].apply(limpar_valor)

    # conversão de data
    df['Data Lançamento'] = pd.to_datetime(
        df['Data Lançamento'],
        dayfirst=True,
        errors='coerce'
    )

    # remove dados inválidos
    df = df.dropna(subset=['Data Lançamento', 'Valor'])

    # criação de variável temporal
    df['Mes'] = df['Data Lançamento'].dt.strftime('%B')

    return df