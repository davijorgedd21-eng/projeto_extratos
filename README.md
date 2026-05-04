# Sistema de Análise de Extratos Bancários

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python">
  <img src="https://img.shields.io/badge/Pandas-Data%20Pipeline-150458?style=for-the-badge">
  <img src="https://img.shields.io/badge/Matplotlib-Visualization-orange?style=for-the-badge">
  <img src="https://img.shields.io/badge/ReportLab-PDF-red?style=for-the-badge">
  <img src="https://img.shields.io/badge/Automation-Watchdog-green?style=for-the-badge">
</p>

---

## Visão geral do sistema

Este projeto automatiza o processamento, padronização e análise de extratos bancários em formato CSV.

O sistema detecta novos arquivos automaticamente, processa os dados, gera análises financeiras e exporta relatórios completos em PDF com gráficos e tabelas.

---

## Arquitetura da solução

O sistema foi dividido em módulos independentes para garantir organização, escalabilidade e manutenção simples.

Cada módulo possui uma responsabilidade específica dentro do pipeline de dados.

---

## Pipeline de processamento de dados

O sistema deve receber os arquvios ".csv" dentro da pasta "extratos". Após isso, caso o "watchdog.py" já tenha sido inicializado, o processo será feito automaticamente. Caso não, precisa ser executado o "main.py":

CSV recebido → Monitoramento automático → Padronização → Consolidação → Análise → Geração de PDF e gráficos


---

## Capacidades analíticas

O sistema realiza automaticamente:

- Cálculo de entradas e saídas financeiras
- Identificação de maior entrada e maior gasto
- Agrupamento por histórico de transações
- Classificação automática por categorias:
  - Boletos
  - Gastos pessoais
  - Compras no débito
- Análise de comportamento de gastos por dia
- Comparação entre meses
- Consolidação histórica dos dados

---

## Geração automatizada de relatórios

Para cada mês processado, o sistema gera automaticamente:

- Relatório financeiro em PDF
- Tabela de dados brutos (extrato completo)
- Tabela de dados analisados (agrupamentos)
- Gráficos financeiros automáticos

---

## Estrutura do projeto
```
projeto_extratos/
│
├── extratos/ # arquivos CSV de entrada
├── extratos_tratados/ # arquivos padronizados
├── graficos_resumo/ # gráficos gerados automaticamente
├── resumo_mes/ # relatórios em PDF
│
├── watcher.py # monitoramento automático de arquivos
├── analise.py # engine de análise e geração de relatórios
├── padronizar.py # normalização e tratamento de dados
├── processamento.py # limpeza inicial dos dados
├── renomear.py # padronização de nomes de arquivos
└── main.py # execução manual do pipeline
```
---

## Modo de execução

### Execução automática (recomendado)

python watcher.py

O sistema ficará monitorando a pasta extratos/ em tempo real.

### Execução manual

python main.py

## Stack tecnológica
- Python 3.10+
- Pandas
- Matplotlib
- Watchdog
- ReportLab

---
## Saída do sistema

### O sistema gera automaticamente:
- Relatórios financeiros mensais em PDF
- Gráficos de análise de gastos
- Consolidação de transações
- Comparação entre meses
- Base histórica de dados processados
---
## Requisitos dos dados

Os arquivos CSV devem conter estrutura semelhante a extratos bancários:

- Data Lançamento
- Histórico
- Valor
- Saldo
---
## Roadmap de evolução
- Dashboard interativo com Streamlit
- API para integração com outros sistemas
- Integração com WhatsApp para inserção de gastos
- Classificação automática de categorias com IA
- Armazenamento em banco de dados (SQLite/PostgreSQL)
- Execução como serviço em background
---
## Autor
Projeto pessoal desenvolvido com foco em:
- Automação financeira
- Engenharia de dados com Python
- Análise e visualização de dados
- Construção de pipelines automatizados
---
# Destaque do projeto

Este sistema transforma extratos bancários brutos em relatórios financeiros completos de forma totalmente automática, eliminando a necessidade de análise manual.

<p align="center"> Sistema em constante evolução focado em automação e análise de dados financeiros </p>

---
