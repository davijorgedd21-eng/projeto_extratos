import time
import os
import shutil
import traceback

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from padronizar import padronizar_extrato
from analise import analisar
import pandas as pd


# CLASSE RESPONSÁVEL POR MONITORAR A PASTA
class MonitorExtratos(FileSystemEventHandler):

    # EVENTO: QUANDO UM ARQUIVO NOVO É CRIADO
    def on_created(self, event):

        try:
            # ignora pastas
            if event.is_directory:
                return

            # filtra apenas CSV
            if not event.src_path.endswith('.csv'):
                return

            print(f'Novo arquivo detectado: {event.src_path}')

            # espera o arquivo terminar de ser salvo pelo sistema
            time.sleep(2)

            # PADRONIZAÇÃO DO EXTRATO
            df = padronizar_extrato(event.src_path)

            # extrai mês e ano do próprio conteúdo
            mes = df['Data Lançamento'].dt.strftime('%B').iloc[0]
            ano = int(df['Data Lançamento'].dt.year.iloc[0])

            # PASTA DE ARQUIVOS TRATADOS
            os.makedirs('extratos_tratados', exist_ok=True)

            # cria novo nome padrão
            novo_nome = f'extratos_tratados/{ano}_{mes}.csv'

            # move arquivo original para pasta tratada
            shutil.move(event.src_path, novo_nome)

            # salva versão padronizada
            df.to_csv(novo_nome, index=False)

            # RECARREGA TODOS OS ARQUIVOS TRATADOS
            arquivos = [
                f'extratos_tratados/{f}'
                for f in os.listdir('extratos_tratados')
                if f.endswith('.csv')
            ]

            lista = [pd.read_csv(a) for a in arquivos]

            df_total = pd.concat(lista, ignore_index=True)

            # EXECUTA ANÁLISE COMPLETA
            analisar(df_total)

        except Exception:
            # mostra erro completo sem travar o watcher
            traceback.print_exc()


# INICIALIZAÇÃO DO MONITORAMENTO
if __name__ == "__main__":

    # pasta que será monitorada
    pasta = 'extratos'

    # garante que exista
    os.makedirs(pasta, exist_ok=True)

    # cria observer do watchdog
    observer = Observer()
    observer.schedule(MonitorExtratos(), pasta, recursive=False)

    observer.start()
    print('Monitorando pasta...')

    # mantém processo rodando
    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        observer.stop()

    observer.join()