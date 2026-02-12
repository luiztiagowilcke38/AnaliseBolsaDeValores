import pandas as pd
import matplotlib.pyplot as plt
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_IMAGENS
from modulo_02_ferramentas import configurar_logger

def grafico_comparativo_performance():
    logger = configurar_logger()
    logger.info("Gerando Gráfico Comparativo de Performance Normalizada...")
    
    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    df['Date'] = pd.to_datetime(df['Date'])
    
    plt.figure(figsize=(14, 8))
    
    for ticker in df['Ticker'].unique():
        dados = df[df['Ticker'] == ticker].copy()
        dados.set_index('Date', inplace=True)
        
        # Normalizar base 100
        dados['Normalizado'] = (dados['Adj Close'] / dados['Adj Close'].iloc[0]) * 100
        
        plt.plot(dados.index, dados['Normalizado'], label=ticker)
        
    plt.title('Performance Comparativa (Base 100)')
    plt.axhline(100, color='black', linestyle='--')
    plt.legend()
    plt.grid(True)
    
    arquivo_img = os.path.join(DIRETORIO_IMAGENS, 'grafico_comparativo_performance.png')
    plt.savefig(arquivo_img)
    plt.close()
    logger.info(f"Gráfico salvo: {arquivo_img}")

if __name__ == "__main__":
    grafico_comparativo_performance()
