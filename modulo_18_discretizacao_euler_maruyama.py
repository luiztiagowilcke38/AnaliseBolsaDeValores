import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from modulo_01_configuracao import ARQUIVO_DADOS_TRATADOS, DIRETORIO_RESULTADOS
from modulo_02_ferramentas import configurar_logger

def discretizacao_euler_maruyama():
    logger = configurar_logger()
    logger.info("Simulando via Discretização Euler-Maruyama...")
    
    caminho_vol = os.path.join(DIRETORIO_RESULTADOS, 'volatilidade_ativos.csv')
    df_vol = pd.read_csv(caminho_vol)
    df_precos = pd.read_csv(ARQUIVO_DADOS_TRATADOS)
    
    # Apenas para IBOVESPA como exemplo detalhado
    ticker = '^BVSP'
    if ticker not in df_vol['Ticker'].values:
        ticker = df_vol['Ticker'].iloc[0] # Fallback
    
    params = df_vol[df_vol['Ticker'] == ticker].iloc[0]
    mu = params['Retorno_Medio_Anual']
    sigma = params['Volatilidade_Historica_Anual']
    S0 = df_precos[df_precos['Ticker'] == ticker]['Adj Close'].iloc[-1]
    
    T = 14 / 252
    N = 14
    dt = T / N
    M = 100 # Número de caminhos
    
    S = np.zeros((M, N + 1))
    S[:, 0] = S0
    
    # Euler-Maruyama
    # dS = mu*S*dt + sigma*S*dW
    for t in range(1, N + 1):
        Z = np.random.normal(0, 1, M)
        dS = mu * S[:, t-1] * dt + sigma * S[:, t-1] * np.sqrt(dt) * Z
        S[:, t] = S[:, t-1] + dS
        
    logger.info(f"Euler-Maruyama {ticker}: Média Final = {S[:, -1].mean():.2f}")
    
    # Salvar trajetória média
    path_df = pd.DataFrame(S.T)
    arquivo_out = os.path.join(DIRETORIO_RESULTADOS, 'trajetorias_euler_maruyama.csv')
    path_df.to_csv(arquivo_out, index=False)
    logger.info(f"Trajetórias salvas em {arquivo_out}")

if __name__ == "__main__":
    discretizacao_euler_maruyama()
