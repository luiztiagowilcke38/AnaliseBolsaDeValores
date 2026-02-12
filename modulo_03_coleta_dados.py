import yfinance as yf
import pandas as pd
from modulo_01_configuracao import TICKERS, DATA_INICIO, DATA_FIM, ARQUIVO_DADOS_BRUTOS
from modulo_02_ferramentas import configurar_logger, criar_diretorios

def coletar_dados():
    """Coleta dados históricos do Yahoo Finance com tratamento para MultiIndex."""
    logger = configurar_logger()
    criar_diretorios()
    
    logger.info(f"Iniciando coleta de dados de {DATA_INICIO} até {DATA_FIM}...")
    
    dados_lista = []
    
    for ticker in TICKERS:
        logger.info(f"Baixando dados para: {ticker}")
        try:
            # Baixa dados diários
            # auto_adjust=False pode trazer Adj Close explicitamente, mas se não vier, usamos Close
            df = yf.download(ticker, start=DATA_INICIO, end=DATA_FIM, progress=False, auto_adjust=False)
            
            if not df.empty:
                # Tratar MultiIndex nas colunas
                if isinstance(df.columns, pd.MultiIndex):
                    # Se o nível 1 for o ticker, removemos para facilitar
                    # Ex: ('Close', 'VALE3.SA') -> 'Close'
                    try:
                        df.columns = df.columns.droplevel(1)
                    except IndexError:
                        pass # Se não tiver nível 1, segue
                
                # Garantir que temos Adj Close
                if 'Adj Close' not in df.columns:
                    if 'Close' in df.columns:
                        logger.warning(f"'Adj Close' não encontrado para {ticker}. Usando 'Close' como proxy.")
                        df['Adj Close'] = df['Close']
                    else:
                        logger.error(f"Sem coluna de preço ('Close' ou 'Adj Close') para {ticker}.")
                        continue

                # Selecionar apenas colunas de interesse que existem
                cols_interesse = ['Adj Close', 'Close', 'High', 'Low', 'Open', 'Volume']
                cols_presentes = [c for c in cols_interesse if c in df.columns]
                
                df_final = df[cols_presentes].copy()
                df_final['Ticker'] = ticker
                dados_lista.append(df_final)
                
            else:
                logger.warning(f"Nenhum dado retornado para {ticker}")
        
        except Exception as e:
            logger.error(f"Erro ao baixar {ticker}: {e}")
    
    if dados_lista:
        dados_completos = pd.concat(dados_lista)
        
        # Resetar índice para trazer a Data como coluna
        dados_completos.reset_index(inplace=True)
        
        # Salvar
        dados_completos.to_csv(ARQUIVO_DADOS_BRUTOS, index=False)
        logger.info(f"Dados salvos com sucesso em: {ARQUIVO_DADOS_BRUTOS}")
        print(dados_completos.head())
        print(f"Total de registros: {len(dados_completos)}")
    else:
        logger.error("Falha total na coleta de dados.")

if __name__ == "__main__":
    coletar_dados()
