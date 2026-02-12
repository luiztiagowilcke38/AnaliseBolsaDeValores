import pandas as pd
import matplotlib.pyplot as plt
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_IMAGENS, NOMES_TICKERS
from modulo_02_ferramentas import configurar_logger

def grafico_volatilidade_movel():
    logger = configurar_logger()
    logger.info("Gerando Gráfico de Volatilidade Móvel (Janela 21 dias)...")
    
    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    df['Date'] = pd.to_datetime(df['Date'])
    
    plt.figure(figsize=(14, 8))
    
    for ticker in df['Ticker'].unique():
        dados = df[df['Ticker'] == ticker].copy()
        
        # Volatilidade móvel anualizada (Janela de 21 dias ~ 1 mês)
        dados['Vol_Movel'] = dados['Retorno_Log'].rolling(window=21).std() * (252**0.5)
        
        plt.plot(dados['Date'], dados['Vol_Movel'], label=ticker)
    
    plt.title('Volatilidade Histórica Móvel (21 dias) - Comparativo')
    plt.legend()
    plt.grid(True)
    
    arquivo_img = os.path.join(DIRETORIO_IMAGENS, 'grafico_volatilidade_comparativa.png')
    plt.savefig(arquivo_img)
    plt.close()
    logger.info(f"Gráfico salvo: {arquivo_img}")

if __name__ == "__main__":
    grafico_volatilidade_movel()
