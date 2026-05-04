import matplotlib
matplotlib.use('Agg')  # evita erro de interface gráfica em thread

import pandas as pd
import matplotlib.pyplot as plt
import os

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors


# FUNÇÃO: GERA RELATÓRIO POR MÊS
def resumo_por_mes(df_total):

    # cria pastas de saída
    os.makedirs('resumo_mes', exist_ok=True)
    os.makedirs('graficos_resumo', exist_ok=True)

    styles = getSampleStyleSheet()

    # identifica todos os meses existentes
    meses = df_total['Mes'].dropna().unique()

    # LOOP POR MÊS
    for mes in meses:

        # filtra dados do mês atual
        df_mes = df_total[df_total['Mes'] == mes].copy()

        if df_mes.empty:
            continue

        ano = int(df_mes['Data Lançamento'].dt.year.mode()[0])

        # TABELA BRUTA (SEM FILTRO)
        df_bruto = df_mes.copy()

        df_bruto_pdf = df_bruto[['Data Lançamento', 'Histórico', 'Valor', 'Saldo']]

        # LIMPEZA PARA ANÁLISE
        df_mes['Histórico'] = df_mes['Histórico'].astype(str).str.strip()
        df_mes['Dia'] = df_mes['Data Lançamento'].dt.day

        # AGRUPAMENTO POR HISTÓRICO
        df_total_mes = (
            df_mes.groupby('Histórico')[['Valor', 'Saldo']]
            .sum()
            .reset_index()
            .sort_values(by='Valor', ascending=False)
        )

        # separação financeira
        entradas = df_mes[df_mes['Valor'] > 0]
        gastos = df_mes[df_mes['Valor'] < 0]

        total_gasto = gastos['Valor'].sum()
        total_recebido = entradas['Valor'].sum()
        saldo_final = df_mes['Saldo'].iloc[-1]

        # CATEGORIZAÇÃO
        df_mes['Categoria'] = df_mes['Histórico'].replace({
            'Pagamento efetuado': 'Boletos',
            'Pix enviado': 'Gastos Pessoais',
            'Compra no débito': 'Gastos Pessoais'
        })

        categoria_top = (
            df_mes.groupby('Categoria')['Valor']
            .sum()
            .abs()
            .idxmax()
            if df_mes['Categoria'].notna().any()
            else 'N/A'
        )

        dia_top = (
            df_mes[df_mes['Valor'] < 0]
            .groupby('Dia')
            .size()
            .idxmax()
            if not gastos.empty
            else 'N/A'
        )

        # GRÁFICOS
        g1 = f'graficos_resumo/{ano}_{mes}_tipo.png'
        g2 = f'graficos_resumo/{ano}_{mes}_dia.png'
        g3 = f'graficos_resumo/{ano}_{mes}_categoria.png'

        # gráfico por tipo
        plt.figure()
        df_total_mes[df_total_mes['Valor'] != 0].plot.barh(
            x='Histórico',
            y='Valor'
        )
        plt.title('Total por tipo')
        plt.tight_layout()
        plt.savefig(g1)
        plt.close()

        # gráfico por dia
        df_dias = df_mes[df_mes['Valor'] < 0].groupby('Dia').size()
        if not df_dias.empty:
            plt.figure()
            df_dias.plot()
            plt.title('Gastos por dia')
            plt.savefig(g2)
            plt.close()

        # gráfico por categoria
        df_cat = df_mes.groupby('Categoria')['Valor'].sum().abs()
        if not df_cat.empty:
            plt.figure()
            df_cat.plot(kind='bar')
            plt.title('Gastos por categoria')
            plt.xticks(rotation=0)
            plt.tight_layout()
            plt.savefig(g3)
            plt.close()

        # GERAÇÃO DO PDF
        caminho_pdf = f'resumo_mes/{ano}_{mes}.pdf'
        doc = SimpleDocTemplate(caminho_pdf)

        conteudo = []

        # título
        conteudo.append(Paragraph(f'Relatório - {mes} {ano}', styles['Title']))
        conteudo.append(Spacer(1, 20))

        # resumo financeiro
        conteudo.append(Paragraph('Resumo geral:', styles['Heading2']))
        conteudo.append(Paragraph(f'Total gasto: R$ {abs(total_gasto):.2f}', styles['Normal']))
        conteudo.append(Paragraph(f'Total recebido: R$ {total_recebido:.2f}', styles['Normal']))
        conteudo.append(Paragraph(f'Saldo final: R$ {saldo_final:.2f}', styles['Normal']))
        conteudo.append(Paragraph(f'Categoria dominante: {categoria_top}', styles['Normal']))
        conteudo.append(Paragraph(f'Dia com mais gastos: {dia_top}', styles['Normal']))

        conteudo.append(Spacer(1, 20))

        # TABELA BRUTA (EXTRATO COMPLETO)
        conteudo.append(Paragraph('Dados brutos do extrato:', styles['Heading2']))
        conteudo.append(Spacer(1, 10))

        dados_bruto = [df_bruto_pdf.columns.tolist()] + df_bruto_pdf.values.tolist()

        tabela_bruta = Table(dados_bruto)

        tabela_bruta.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTSIZE', (0, 0), (-1, -1), 6)
        ]))

        conteudo.append(tabela_bruta)
        conteudo.append(Spacer(1, 20))

        # TABELA ANALISADA (AGRUPADA)
        conteudo.append(Paragraph('Totais por tipo:', styles['Heading2']))
        conteudo.append(Spacer(1, 10))

        dados = [df_total_mes.columns.tolist()] + df_total_mes.values.tolist()

        tabela = Table(dados)

        tabela.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, -1), 8)
        ]))

        conteudo.append(tabela)
        conteudo.append(Spacer(1, 20))

        # INSERÇÃO DOS GRÁFICOS
        for g in [g1, g2, g3]:
            if os.path.exists(g):
                conteudo.append(Image(g, width=400, height=250))
                conteudo.append(Spacer(1, 20))

        # gera PDF
        doc.build(conteudo)

        print(f'PDF gerado: {caminho_pdf}')


# FUNÇÃO PRINCIPAL DE ENTRADA
def analisar(df_total):

    # valida datas
    df_total['Data Lançamento'] = pd.to_datetime(
        df_total['Data Lançamento'],
        dayfirst=True,
        errors='coerce'
    )

    df_total = df_total.dropna(subset=['Data Lançamento'])

    # valida valores
    df_total['Valor'] = pd.to_numeric(df_total['Valor'], errors='coerce')
    df_total['Saldo'] = pd.to_numeric(df_total['Saldo'], errors='coerce')

    df_total = df_total.dropna(subset=['Valor'])

    # executa análise final
    resumo_por_mes(df_total)

    print('Análise concluída')