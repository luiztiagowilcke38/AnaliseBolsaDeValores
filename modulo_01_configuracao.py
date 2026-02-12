import os
import datetime

# Configurações do Projeto
AUTOR = "Luiz Tiago Wilcke"
DATA_ATUAL = datetime.datetime.now()

# Definição de datas
# 2 anos de dados históricos para treino
DATA_INICIO = (DATA_ATUAL - datetime.timedelta(days=730)).strftime('%Y-%m-%d')
DATA_FIM = DATA_ATUAL.strftime('%Y-%m-%d')

# Tickers da Bolsa Brasileira (B3)
# Incluindo o Índice Bovespa e as principais empresas por peso
TICKERS = [
    '^BVSP',      # Ibovespa
    'VALE3.SA',   # Vale
    'PETR4.SA',   # Petrobras
    'ITUB4.SA',   # Itaú Unibanco
    'BBDC4.SA',   # Bradesco
    'ABEV3.SA',   # Ambev
    'WEGE3.SA',   # Weg
    'BBAS3.SA'    # Banco do Brasil
]

# Aliases para logs e exibições
NOMES_TICKERS = {
    '^BVSP': 'Ibovespa',
    'VALE3.SA': 'Vale S.A.',
    'PETR4.SA': 'Petrobras PN',
    'ITUB4.SA': 'Itaú Unibanco PN',
    'BBDC4.SA': 'Bradesco PN',
    'ABEV3.SA': 'Ambev S.A.',
    'WEGE3.SA': 'WEG S.A.',
    'BBAS3.SA': 'Banco do Brasil ON'
}

# Caminhos de diretórios
DIRETORIO_BASE = os.getcwd()
DIRETORIO_DADOS = os.path.join(DIRETORIO_BASE, 'dados')
DIRETORIO_IMAGENS = os.path.join(DIRETORIO_BASE, 'imagens')
DIRETORIO_RESULTADOS = os.path.join(DIRETORIO_BASE, 'resultados')

# Arquivos
ARQUIVO_DADOS_BRUTOS = os.path.join(DIRETORIO_DADOS, 'cotacoes_brutas.csv')
ARQUIVO_DADOS_TRATADOS = os.path.join(DIRETORIO_DADOS, 'cotacoes_tratadas.csv')
