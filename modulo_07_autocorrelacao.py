import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_IMAGENS, NOMES_TICKERS
from modulo_02_ferramentas import configurar_logger

def analisar_autocorrelacao():
    logger = configurar_logger()
    logger.info("Gerando gráficos de Autocorrelação (ACF) e Autocorrelação Parcial (PACF)...")
    
    if not os.path.exists(ARQUIVO_DADOS_TRATADOS):
        logger.error("Dados não encontrados.")
        return

    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    
    for ticker in df['Ticker'].unique():
        nome = NOMES_TICKERS.get(ticker, ticker)
        series = df[df['Ticker'] == ticker]['Adj Close'].dropna()
        retornos = df[df['Ticker'] == ticker]['Retorno_Log'].dropna()
        
        # Plotar ACF e PACF para os Retornos (mais relevante para modelos ARIMA)
        fig, axes = plt.subplots(1, 2, figsize=(16, 6))
        
        plot_acf(retornos, lags=40, ax=axes[0], title=f'Autocorrelação (ACF) - {nome}')
        plot_pacf(retornos, lags=40, ax=axes[1], title=f'Autocorrelação Parcial (PACF) - {nome}')
        
        arquivo_img = os.path.join(DIRETORIO_IMAGENS, f'acf_pacf_{ticker}.png')
        plt.savefig(arquivo_img)
        plt.close()
        logger.info(f"Gráfico salvo: {arquivo_img}")

if __name__ == "__main__":
    analisar_autocorrelacao()
