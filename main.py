import os
import pandas as pd

from processamento import tratar_extrato
from analise import analisar

# CONFIGURAÇÃO DA PASTA DE ENTRADA
PASTA_EXTRATOS = 'extratos'

# lista onde todos os DataFrames serão armazenados
dfs = []

# LEITURA DE TODOS OS ARQUIVOS CSV DA PASTA
for arquivo in os.listdir(PASTA_EXTRATOS):

    # CORREÇÃO IMPORTANTE:
    # endswitch NÃO existe em Python → o correto é endswith
    if arquivo.endswith('.csv'):

        # caminho completo do arquivo
        caminho = os.path.join(PASTA_EXTRATOS, arquivo)

        # PADRONIZAÇÃO DO EXTRATO
        df = tratar_extrato(caminho)

        # EXTRAÇÃO DO MÊS PELO NOME DO ARQUIVO
        # Ex: ExtratoAbril.csv → Abril
        mes = arquivo.replace('Extrato', '').replace('.csv', '')

        df['Mes'] = mes

        # adiciona à lista geral
        dfs.append(df)

# JUNÇÃO DE TODOS OS EXTRATOS EM UM ÚNICO DATAFRAME
df_total = pd.concat(dfs, ignore_index=True)


# EXECUÇÃO DA ANÁLISE COMPLETA
analisar(df_total)


# mensagem final do pipeline
print('Processamento Concluído !!')