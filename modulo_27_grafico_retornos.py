import pandas as pd
import matplotlib.pyplot as plt
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_IMAGENS, NOMES_TICKERS
from modulo_02_ferramentas import configurar_logger

def grafico_retornos():
    logger = configurar_logger()
    logger.info("Gerando Gráfico de Retornos Diários...")
    
    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    df['Date'] = pd.to_datetime(df['Date'])
    
    for ticker in df['Ticker'].unique():
        dados = df[df['Ticker'] == ticker]
        
        plt.figure(figsize=(12, 6))
        plt.plot(dados['Date'], dados['Retorno_Log'], label='Retorno Log', color='purple', alpha=0.7)
        plt.axhline(0, color='black', linestyle='-', linewidth=0.5)
        plt.axhline(dados['Retorno_Log'].mean(), color='red', linestyle='--', label='Média')
        
        # Destaque para volatilidade alta (3 desvios padrão)
        std = dados['Retorno_Log'].std()
        plt.axhline(3*std, color='orange', linestyle=':', label='+3 Sigma')
        plt.axhline(-3*std, color='orange', linestyle=':', label='-3 Sigma')
        
        nome = NOMES_TICKERS.get(ticker, ticker)
        plt.title(f'Retornos Diários - {nome}')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        arquivo_img = os.path.join(DIRETORIO_IMAGENS, f'grafico_retornos_{ticker}.png')
        plt.savefig(arquivo_img)
        plt.close()

if __name__ == "__main__":
    grafico_retornos()
