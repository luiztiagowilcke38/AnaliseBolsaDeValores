import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_IMAGENS, NOMES_TICKERS
from modulo_02_ferramentas import configurar_logger

def decompor_series():
    logger = configurar_logger()
    logger.info("Realizando Decomposição Sazonal das séries...")
    
    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    df['Date'] = pd.to_datetime(df['Date'])
    
    for ticker in df['Ticker'].unique():
        nome = NOMES_TICKERS.get(ticker, ticker)
        
        # Preparar série com índice temporal
        dados_ticker = df[df['Ticker'] == ticker].set_index('Date')
        original_series = dados_ticker['Adj Close'].asfreq('B').ffill()
        
        try:
            # Decomposição Aditiva (assumindo período de ~5 dias úteis por semana ou 20 por mês)
            # Usando period=5 para sazonalidade semanal
            result = seasonal_decompose(original_series, model='additive', period=5)
            
            fig = result.plot()
            fig.set_size_inches(14, 10)
            fig.suptitle(f'Decomposição Sazonal - {nome}', fontsize=16)
            
            arquivo_img = os.path.join(DIRETORIO_IMAGENS, f'decomposicao_{ticker}.png')
            plt.savefig(arquivo_img)
            plt.close()
            logger.info(f"Decomposição salva: {arquivo_img}")
            
        except Exception as e:
            logger.error(f"Erro ao decompor série de {ticker}: {e}")

if __name__ == "__main__":
    decompor_series()
