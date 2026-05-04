import pandas as pd

def tratar_extrato(caminho_arquivo):

    # Leitura do arquivo CSV do extrato bancário
    # skiprows ignora linhas iniciais irrelevantes do banco
    df = pd.read_csv(
        caminho_arquivo,
        sep=';',
        encoding='utf-8',
        skiprows=4
    )

    # Ordena os dados por data para garantir sequência cronológica
    df = df.sort_values(by='Data Lançamento')

    # Conversão das colunas financeiras (Valor e Saldo) para float
    # Remove separador de milhar e ajusta vírgula decimal
    for col in ['Valor', 'Saldo']:
        df[col] = (
            df[col]
            .astype(str)
            .str.replace('.', '', regex=False)
            .str.replace(',', '.', regex=False)
            .astype(float)
        )

    # Remove espaços extras da coluna de histórico para padronização
    df['Histórico'] = df['Histórico'].str.strip()

    # Remove registros irrelevantes que não fazem parte da análise financeira
    df = df[df['Histórico'] != 'Crédito liberado']

    # Retorna o DataFrame já limpo e pronto para análise
    return df