import os
import re

# Mapeamento de meses (continua igual)
MESES = {
    '01': 'Janeiro',
    '02': 'Fevereiro',
    '03': 'Março',
    '04': 'Abril',
    '05': 'Maio',
    '06': 'Junho',
    '07': 'Julho',
    '08': 'Agosto',
    '09': 'Setembro',
    '10': 'Outubro',
    '11': 'Novembro',
    '12': 'Dezembro'
}


def extrair_mes(nome_arquivo):
    """
    Extrai o mês do nome do arquivo de forma flexível,
    sem depender da posição dos elementos no nome.
    """

    # Procura qualquer padrão de mês no nome (01 até 12)
    # Ex: Extrato-01-03-2026-a-31-03-2026.csv
    padrao = re.search(r'-(0[1-9]|1[0-2])-', nome_arquivo)

    if padrao:
        return padrao.group(1)

    # Caso não encontre no padrão "-MM-"
    # tenta buscar isoladamente um mês válido no nome
    for mes in MESES.keys():
        if f'-{mes}-' in nome_arquivo:
            return mes

    return None


def renomear_arquivo(caminho_arquivo):

    # Extrai apenas o nome do arquivo
    nome = os.path.basename(caminho_arquivo)

    try:
        # Extrai o mês de forma inteligente (sem posição fixa)
        mes_num = extrair_mes(nome)

        # Validação do mês encontrado
        if not mes_num:
            print(f"Mês não identificado no arquivo: {nome}")
            return None

        # Converte número do mês para nome
        mes_nome = MESES.get(mes_num)

        # Segurança extra (caso algo inesperado aconteça)
        if not mes_nome:
            print(f"Mês inválido: {mes_num}")
            return None

        # Monta novo nome padronizado
        novo_nome = f'Extrato{mes_nome}.csv'

        # Caminho completo do novo arquivo
        novo_caminho = os.path.join(
            os.path.dirname(caminho_arquivo),
            novo_nome
        )

        # Evita sobrescrita de arquivos existentes
        if os.path.exists(novo_caminho):
            print(f"{novo_nome} já existe, pulando...")
            return None

        # Executa renomeação
        os.rename(caminho_arquivo, novo_caminho)

        # Log de sucesso
        print(f'Renomeado: {nome} -> {novo_nome}')

        return novo_caminho

    except Exception as e:
        # Tratamento de erro geral
        print(f'Erro ao renomear {nome}: {e}')
        return None