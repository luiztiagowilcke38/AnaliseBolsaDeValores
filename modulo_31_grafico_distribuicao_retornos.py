import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_IMAGENS
from modulo_02_ferramentas import configurar_logger

def grafico_distribuicao():
    logger = configurar_logger()
    logger.info("Gerando Gráfico de Distribuição dos Retornos...")
    
    df = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    
    # Filtrar IBOV e VALE
    df_filtered = df[df['Ticker'].isin(['^BVSP', 'VALE3.SA'])]
    
    plt.figure(figsize=(12, 6))
    
    for ticker in df_filtered['Ticker'].unique():
        subset = df_filtered[df_filtered['Ticker'] == ticker]
        sns.kdeplot(subset['Retorno_Log'], label=ticker, fill=True, alpha=0.3)
        
    plt.title('Distribuição de Densidade dos Retornos (KDE)')
    plt.xlabel('Retorno Logarítmico')
    plt.legend()
    plt.grid(True)
    
    arquivo_img = os.path.join(DIRETORIO_IMAGENS, 'grafico_distribuicao_retornos.png')
    plt.savefig(arquivo_img)
    plt.close()
    logger.info(f"Gráfico salvo: {arquivo_img}")

if __name__ == "__main__":
    grafico_distribuicao()
