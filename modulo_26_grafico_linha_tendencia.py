import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_IMAGENS, NOMES_TICKERS
from modulo_02_ferramentas import configurar_logger

def grafico_tendencia():
    logger = configurar_logger()
    logger.info("Gerando Gráfico de Linha de Tendência...")
    
    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    df['Date'] = pd.to_datetime(df['Date'])
    
    for ticker in df['Ticker'].unique():
        dados = df[df['Ticker'] == ticker].copy()
        
        # Calcular tendência linear
        x = np.arange(len(dados))
        y = dados['Adj Close'].values
        z = np.polyfit(x, y, 1)
        p = np.poly1d(z)
        
        plt.figure(figsize=(12, 6))
        plt.plot(dados['Date'], y, label='Preço Ajustado', linewidth=1.5)
        plt.plot(dados['Date'], p(x), "r--", label=f'Tendência Linear (y={z[0]:.4f}x + {z[1]:.2f})')
        
        nome = NOMES_TICKERS.get(ticker, ticker)
        plt.title(f'Tendência de Preço - {nome}')
        plt.legend()
        plt.grid(True)
        
        arquivo_img = os.path.join(DIRETORIO_IMAGENS, f'grafico_tendencia_{ticker}.png')
        plt.savefig(arquivo_img)
        plt.close()

if __name__ == "__main__":
    grafico_tendencia()
