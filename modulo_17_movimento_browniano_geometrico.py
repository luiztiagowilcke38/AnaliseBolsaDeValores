import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_RESULTADOS, DIRETORIO_IMAGENS
from modulo_02_ferramentas import configurar_logger

def simular_gbm():
    logger = configurar_logger()
    logger.info("Simulando Movimento Browniano Geométrico (GBM)...")
    
    # Ler volatilidades calculadas anteriormente
    caminho_vol = os.path.join(DIRETORIO_RESULTADOS, 'volatilidade_ativos.csv')
    if not os.path.exists(caminho_vol):
        logger.error("Arquivo de volatilidade não encontrado. Execute o modulo 16 primeiro.")
        return

    df_vol = pd.read_csv(caminho_vol)
    df_precos = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    
    # Configuração da Simulação
    T = 14 / 252 # 14 dias (2 semanas) em anos
    dt = 1 / 252 # passo diário
    N = 14       # número de passos
    num_simulacoes = 1000
    
    for ticker in df_vol['Ticker'].unique():
        # Parâmetros
        params = df_vol[df_vol['Ticker'] == ticker].iloc[0]
        mu = params['Retorno_Medio_Anual']
        sigma = params['Volatilidade_Historica_Anual']
        
        # Preço inicial (último fechamento)
        S0 = df_precos[df_precos['Ticker'] == ticker]['Adj Close'].iloc[-1]
        
        # Matriz de Preços: [Simulações x Dias]
        S = np.zeros((num_simulacoes, N + 1))
        S[:, 0] = S0
        
        # Simulação
        for t in range(1, N + 1):
            Z = np.random.normal(0, 1, num_simulacoes)
            # Solução exata do GBM
            S[:, t] = S[:, t-1] * np.exp((mu - 0.5 * sigma**2) * dt + sigma * np.sqrt(dt) * Z)
            
        # Gráfico
        plt.figure(figsize=(10, 6))
        plt.plot(S.T, color='blue', alpha=0.1)
        plt.plot(S.T.mean(axis=1), color='red', linewidth=3, label='Média das Simulações')
        plt.title(f'Simulações GBM - {ticker} (14 Dias)')
        plt.xlabel('Dias')
        plt.ylabel('Preço Estimado')
        plt.legend()
        plt.grid(True)
        
        arquivo_img = os.path.join(DIRETORIO_IMAGENS, f'simulacao_gbm_{ticker}.png')
        plt.savefig(arquivo_img)
        plt.close()
        
        # Resultado Numérico da Média Final
        preco_final_medio = S[:, -1].mean()
        logger.info(f"{ticker}: Preço Inicial={S0:.2f}, Previsão GBM (Média)={preco_final_medio:.2f}")

if __name__ == "__main__":
    simular_gbm()
